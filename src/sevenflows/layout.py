"""Where the shipped plugin sits, and the eval root staged from it.

Only plugins/7flows reaches an install, so evals stay at the repo root. But
`claude plugin eval` reads cases only from inside the plugin root (it refuses
`..` and symlinked roots), so `stage` copies the plugin and evals/ together
into build/, where nothing ships.
"""

import shutil
from pathlib import Path

PLUGIN = Path("plugins/7flows")
SKILLS = PLUGIN / "skills"
PLUGIN_JSON = PLUGIN / ".claude-plugin" / "plugin.json"
STAGED = Path("build/eval/7flows")


def stage(root: Path) -> Path:
    """Copy the plugin and its eval suite into one root; return its path."""
    staged = root / STAGED
    if staged.exists():
        shutil.rmtree(staged)
    shutil.copytree(root / PLUGIN, staged)
    # Results and resumed-session logs belong to the run that wrote them.
    shutil.copytree(
        root / "evals",
        staged / "evals",
        ignore=shutil.ignore_patterns("results", "*-*-*-*-*.jsonl"),
    )
    return staged
