"""Where the shipped plugin sits, and the eval root staged from it.

Only plugins/7flows reaches an install, so evals stay at the repo root. But
`claude plugin eval` reads cases only from inside the plugin root (it refuses
`..` and symlinked roots), so `stage` copies the plugin and evals/ together
into build/, where nothing ships.

A staged copy is HEAD's, committed and stamped, so a release can tell whether
the run it reads graded what it is about to tag.
"""

import shutil
import subprocess
import tempfile
from collections.abc import Callable
from pathlib import Path

PLUGIN = Path("plugins/7flows")
SKILLS = PLUGIN / "skills"
PLUGIN_JSON = PLUGIN / ".claude-plugin" / "plugin.json"
STAGED = Path("build/eval/7flows")
STAMP = "staged-from"
# What a run grades: the skills, the cases, and the method they are built from.
GRADED_TREES = ("plugins", "evals", "method")


# Written after the run, about it (C22): never graded, so never in the stamp.
READINGS = "evals/readings"


def head_stamp(run: Callable[[list[str]], str]) -> str:
    """HEAD's graded content: plugins, method, every entry of evals but readings."""
    trees = run(["git", "rev-parse", "HEAD:plugins", "HEAD:method"])
    evals = run(["git", "ls-tree", "HEAD", "evals/"]).splitlines()
    return trees + "".join(f"{e}\n" for e in evals if not e.endswith(f"\t{READINGS}"))


def _git(root: Path, command: list[str]) -> str:
    return subprocess.run(
        [command[0], "-C", str(root), *command[1:]],
        check=True,
        capture_output=True,
        text=True,
    ).stdout


def stage(root: Path) -> Path:
    """Copy HEAD's plugin and eval suite into one root; return its path."""
    graded = ["--", *GRADED_TREES, f":(exclude){READINGS}"]
    if _git(root, ["git", "status", "--porcelain", *graded]).strip():
        raise ValueError(
            "plugins/, evals/ or method/ have uncommitted changes: commit them first,"
            " so the run grades what a release would tag"
        )
    staged = root / STAGED
    results = staged / "evals" / "results"
    with tempfile.TemporaryDirectory() as keep:
        # Results live in the root the runner evaluates; a re-run stages again
        # and must not wipe the full run it completes.
        kept = Path(keep) / "results"
        if results.is_dir():
            shutil.move(results, kept)
        if staged.exists():
            shutil.rmtree(staged)
        shutil.copytree(root / PLUGIN, staged)
        shutil.copytree(
            root / "evals",
            staged / "evals",
            ignore=shutil.ignore_patterns("results", "readings", "*-*-*-*-*.jsonl"),
        )
        if kept.is_dir():
            shutil.move(kept, results)
    (staged / STAMP).write_text(head_stamp(lambda c: _git(root, c)), encoding="utf-8")
    return staged
