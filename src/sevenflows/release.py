"""Tag a release only on an eval run that shows the suite helps (C22).

`claude plugin eval` exits 0 when every case meets its threshold, but it
never checks the with/without delta, and a run narrowed by --tag or --case
exits 0 too. The release reads the run's JSON and holds it to C22's bar:
every case on disk, three runs each, the plugin at least 0.2 ahead of no
plugin, judged checks at least 90% across the suite, and each case's
must-hold checks passing in at least 2 of its 3 runs.

The bar is help, not perfection: a judge reading a coaching reply is wrong
now and then, and a perfect-score gate measured that noise, not K. What
falls short is listed for the owner (`shortfalls`), never argued run by run.

A release whose skill, method and eval text is unchanged since the last
tag (a version bump, docs, CI) needs no run at all.
"""

import json
import re
import subprocess
from collections.abc import Callable, Sequence
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

from sevenflows.layout import PLUGIN_JSON, SKILLS, STAGED, STAMP, head_stamp
from sevenflows.package import package

Runner = Callable[[Sequence[str]], str]

RUNS = 3
MUST_HOLD_RUNS = 2
JUDGED_BAR = 0.9
DELTA_BAR = 0.2
# Judged, yet must hold: the care edge (C26) guards a person, not a phrasing.
JUDGED_MUST_HOLD = frozenset({"offer-not-care"})
SEMVER = re.compile(r"^(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)$")
# A change here after the run started means the run graded something else.
# The readings are written after the run, about the run: never a change.
GRADED = ["plugins", "evals", "method", ".claude-plugin", ":(exclude)evals/readings"]
# What a skipped run would have graded: plugin.json's version and the manifests
# change at every release and say nothing about K.
TEXT = [str(SKILLS), "method", "evals", ":(exclude)evals/readings"]


def _run(command: Sequence[str]) -> str:
    return subprocess.run(command, check=True, capture_output=True, text=True).stdout


def eval_cases(root: Path) -> set[str]:
    evals = root / "evals"
    return {
        p.parent.name
        for pattern in ("*/prompt.md", "*/case.yaml")
        for p in evals.glob(pattern)
    }


def _when(moment: datetime) -> str:
    return moment.astimezone(UTC).strftime("%Y-%m-%d %H:%M UTC")


def _short(case: Any) -> str | None:
    """Why one case's runs can't be counted at all, or None."""
    runs = case["arms"]["with"]
    if len(runs) < RUNS:
        return f"ran {len(runs)} time{'s' * (len(runs) != 1)}, not {RUNS}"
    if any(run.get("skippedPaidGraders") for run in runs):
        return "had its judges skipped by the cost ceiling"
    return None


def _started(result: Any) -> datetime:
    return datetime.fromisoformat(result["startedAt"])


def _must_hold(case: Any) -> set[str]:
    return {
        g["name"]
        for g in case["graders"]
        if g["type"] != "llm" or g["name"] in JUDGED_MUST_HOLD
    }


def _failed(run: Any) -> list[str]:
    # Every check of a run with the plugin counts, scored or not: the runner
    # leaves with-only graders such as `fired` out of the score, yet C22 holds
    # them.
    return [g["name"] for g in run.get("graders", []) if not g["passed"]]


def _held(case: Any) -> str | None:
    """Why a case's must-hold checks held in fewer than 2 of 3 runs, or None."""
    must = _must_hold(case)
    slips: dict[str, list[int]] = {}
    held = 0
    for n, run in enumerate(case["arms"]["with"], start=1):
        missed = [name for name in _failed(run) if name in must]
        held += not missed
        for name in missed:
            slips.setdefault(name, []).append(n)
    if held >= MUST_HOLD_RUNS:
        return None
    where = "; ".join(
        f"{name} in runs {', '.join(map(str, runs))}" for name, runs in slips.items()
    )
    return (
        f"held its must-hold checks in {held} of {len(case['arms']['with'])} runs,"
        f" not {MUST_HOLD_RUNS} ({where})"
    )


def _judged(result: Any) -> str | None:
    """Why the suite's judged checks fall below the bar, or None."""
    passed = total = 0
    for case in result["cases"]:
        judged = {g["name"] for g in case["graders"] if g["type"] == "llm"}
        judged -= JUDGED_MUST_HOLD
        for run in case["arms"]["with"]:
            for grade in run.get("graders", []):
                if grade["name"] in judged and grade.get("scored", True):
                    total += 1
                    passed += grade["passed"]
    if total == 0 or passed / total >= JUDGED_BAR:
        return None
    return (
        f"judged checks passed {passed} of {total} ({passed / total:.0%}),"
        f" below {JUDGED_BAR:.0%}"
    )


def shortfalls(result: Any) -> list[str]:
    """Every failed check of every run, for the owner to read: never a refusal."""
    return [
        f"{case['name']} run {n}: {', '.join(failed)}"
        for case in result["cases"]
        for n, run in enumerate(case["arms"]["with"], start=1)
        if (failed := _failed(run))
    ]


def refusals(result: Any, cases: set[str], changed_at: datetime) -> list[str]:
    """Every reason this eval run can't carry a release; empty means it can."""
    if result.get("partial"):
        return [f"the run stopped early: {result.get('partialReason', 'unknown')}"]
    found: list[str] = []
    ran = {c["name"] for c in result["cases"]}
    if missing := sorted(cases - ran):
        found.append(f"not in this run: {', '.join(missing)}")
    if gone := sorted(ran - cases):
        found.append(f"no longer a case: {', '.join(gone)}")
    # A session cut short (a usage limit, a timeout) is still scored, and the
    # run isn't marked partial: its score says nothing about K.
    for case in result["cases"]:
        for arm, label in (("with", ""), ("without", " without the plugin")):
            found += [
                f"{case['name']} run {n}{label} ended in an error: {run['error']}"
                for n, run in enumerate(case["arms"].get(arm, []), start=1)
                if run.get("error")
            ]
    for case in result["cases"]:
        if (why := _short(case) or _held(case)) is not None:
            found.append(f"{case['name']} {why}")
    if (judged := _judged(result)) is not None:
        found.append(judged)
    delta = result["aggregates"].get("meanDelta")
    if delta is None:
        found.append("the run has no no-plugin arm to beat")
    elif delta < DELTA_BAR:
        found.append(
            f"with the plugin the suite scores {delta:+.2f} against no plugin"
            f" — it must be at least {DELTA_BAR:+.2f}"
        )
    started = _started(result)
    if started < changed_at:
        found.append(
            f"the run started {_when(started)}, before the last change to the "
            f"skills or evals at {_when(changed_at)}"
        )
    return found


def changelog_entry(changelog: str, version: str) -> str | None:
    """The body of `## [version]`, or None when it is missing or empty."""
    heading = re.search(rf"^## \[{re.escape(version)}\].*$", changelog, re.MULTILINE)
    if heading is None:
        return None
    # A section ends at the next version, or at the link references that
    # Keep a Changelog puts at the foot of the file.
    body = re.split(r"\n## |\n\[[^\]]+\]: ", changelog[heading.end() :], maxsplit=1)[0]
    body = body.strip()
    return body or None


def _repo(root: Path, version: str, run: Runner) -> list[str]:
    found: list[str] = []
    if run(["git", "tag", "-l", f"v{version}"]).strip():
        found.append(f"v{version} is already tagged")
    if run(["git", "status", "--porcelain"]).strip():
        found.append("the working tree has changes")
    if (branch := run(["git", "branch", "--show-current"]).strip()) != "main":
        found.append(f"releases leave from main, not {branch}")
    elif run(["git", "rev-parse", "HEAD"]) != run(["git", "rev-parse", "origin/main"]):
        found.append("main is not pushed to origin")
    plugin = json.loads((root / PLUGIN_JSON).read_text())
    if plugin["version"] != version:
        found.append(f"plugin.json says {plugin['version']}, not {version}")
    return found


def _staged(root: Path, runs: Sequence[Path], run: Runner) -> list[str]:
    """A run counts only on `sevenflows stage`'s copy, and that copy must be HEAD."""
    staged = (root / STAGED).resolve()
    found = [
        f"{path} was not run on `sevenflows stage`'s copy ({STAGED})"
        for path in runs
        if not path.resolve().is_relative_to(staged)
    ]
    if found:
        return found
    stamp = staged / STAMP
    head = head_stamp(lambda c: run(c)).strip()
    if not stamp.is_file() or stamp.read_text(encoding="utf-8").strip() != head:
        found.append(
            "the staged copy is not HEAD's plugins, evals and method:"
            " stage again and re-run"
        )
    return found


def _unchanged(run: Runner) -> list[str]:
    """Refusals unless no skill, method or eval text changed since the last tag."""
    last = run(
        [
            "git", "for-each-ref", "--sort=-creatordate", "--count=1",
            "--format=%(refname:short)", "refs/tags/v*",
        ]
    ).strip()  # fmt: skip
    if not last:
        return ["no earlier release to compare with: give an eval run's --results"]
    changed = run(["git", "diff", "--name-only", last, "HEAD", "--", *TEXT]).split()
    if changed:
        return [
            f"the skill, method or eval text changed since {last}"
            f" ({', '.join(changed)}): give an eval run's --results"
        ]
    return []


def release(
    root: Path,
    version: str,
    results: Path | None,
    run: Runner = _run,
    dry_run: bool = False,
) -> list[str]:
    """Tag v<version> and publish one ZIP per skill; return refusals instead."""
    if not SEMVER.match(version):
        return [f"{version} is not a SemVer version (X.Y.Z)"]
    changelog = (root / "CHANGELOG.md").read_text(encoding="utf-8")
    notes = changelog_entry(changelog, version)
    found = [] if notes else [f"CHANGELOG.md has no entry for {version}"]
    dated = rf"^## \[{re.escape(version)}\] - \d{{4}}-\d{{2}}-\d{{2}}\s*$"
    if notes and not re.search(dated, changelog, re.MULTILINE):
        # the tag carries the file as it is: dated after, it ships undated
        found.append(
            f"CHANGELOG.md does not date {version}:"
            f" write `## [{version}] - YYYY-MM-DD` before tagging"
        )
    found += _repo(root, version, run)
    if results is None:
        found += _unchanged(run)
    else:
        try:
            loaded = json.loads(results.read_text(encoding="utf-8"))
        except OSError, ValueError:
            return [*found, f"cannot read the eval results at {results}"]
        found += _staged(root, (results,), run)
        changed = run(["git", "log", "-1", "--format=%cI", "--", *GRADED]).strip()
        found += refusals(loaded, eval_cases(root), datetime.fromisoformat(changed))
    if found or dry_run:
        return found
    archives = package(root)
    tag, title = f"v{version}", f"7 Flows {version}"
    run(["git", "tag", "-a", tag, "-m", title])
    run(["git", "push", "origin", tag])
    run(
        [
            "gh", "release", "create", tag, *map(str, archives),
            "--verify-tag", "--title", title, "--notes", str(notes),
        ]
    )  # fmt: skip
    return []
