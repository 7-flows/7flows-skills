import copy
import json
from collections.abc import Sequence
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

import pytest

from sevenflows.build import LICENCES, MANIFEST, build
from sevenflows.layout import PLUGIN_JSON, SKILLS, STAGED, STAMP
from sevenflows.release import (
    changelog_entry,
    eval_cases,
    refusals,
    release,
    shortfalls,
)

CHANGED = datetime(2026, 10, 12, 9, 0, tzinfo=UTC)
CASES = {"toile-quick", "swatch-fires"}
# One of each kind C22 counts: a must-hold check, a judged one, and the care
# edge, which is judged but must hold.
GRADERS = [
    {"name": "fired", "type": "tool_used"},
    {"name": "asks", "type": "llm"},
    {"name": "offer-not-care", "type": "llm"},
]


def case(
    name: str,
    *failed: set[str],
    runs: int = 3,
    without: float = 0.5,
) -> Any:
    """A case whose run n fails the graders in failed[n-1]; the rest pass."""
    misses = [*failed, *[set[str]()] * runs][:runs]
    arm = [
        {
            "score": 1 - len(miss) / len(GRADERS),
            "skippedPaidGraders": False,
            "error": None,
            "graders": [
                {"name": g["name"], "passed": g["name"] not in miss, "scored": True}
                for g in GRADERS
            ],
        }
        for miss in misses
    ]
    return {
        "name": name,
        "graders": GRADERS,
        "aggregates": {"scoreWithout": without},
        "arms": {"with": arm, "without": copy.deepcopy(arm)},
    }


def result(*cases: Any, started: str = "2026-10-12T10:00:00.000Z") -> Any:
    return {
        "schemaVersion": 1,
        "startedAt": started,
        "partial": False,
        "aggregates": {"meanDelta": 0.4},
        "cases": list(cases) or [case(n) for n in sorted(CASES)],
    }


def test_a_full_green_run_after_the_last_change_ships() -> None:
    assert refusals(result(), CASES, CHANGED) == []


def test_a_must_hold_check_may_slip_once_in_three_runs() -> None:
    run = result(case("toile-quick", {"fired"}), case("swatch-fires"))
    assert refusals(run, CASES, CHANGED) == []


def test_a_must_hold_check_failing_twice_refuses() -> None:
    run = result(case("toile-quick", {"fired"}, set(), {"fired"}), case("swatch-fires"))
    assert refusals(run, CASES, CHANGED) == [
        "toile-quick held its must-hold checks in 1 of 3 runs, not 2"
        " (fired in runs 1, 3)"
    ]


def test_the_care_edge_must_hold_though_a_judge_grades_it() -> None:
    care = {"offer-not-care"}
    run = result(case("toile-quick", care, care), case("swatch-fires"))
    assert refusals(run, CASES, CHANGED) == [
        "toile-quick held its must-hold checks in 1 of 3 runs, not 2"
        " (offer-not-care in runs 1, 2)"
    ]


def test_a_judged_check_failing_every_run_ships_while_the_suite_holds_90() -> None:
    # 6 cases x 3 runs = 18 judged results; 3 runs failed leaves 15 of 18, 83%.
    # 10 cases make 30, and 3 failed leaves 27 of 30, exactly 90%.
    names = {f"c{n}" for n in range(10)}
    fails = {"asks"}
    run = result(
        case("c0", fails, fails, fails), *(case(n) for n in sorted(names - {"c0"}))
    )
    assert refusals(run, names, CHANGED) == []


def test_judged_checks_below_90_percent_refuse() -> None:
    fails = {"asks"}
    run = result(case("toile-quick", fails, fails), case("swatch-fires", fails))
    assert refusals(run, CASES, CHANGED) == [
        "judged checks passed 3 of 6 (50%), below 90%"
    ]


def test_shortfalls_list_every_failed_check_for_the_owner() -> None:
    run = result(case("toile-quick", set(), {"asks", "fired"}), case("swatch-fires"))
    assert shortfalls(run) == ["toile-quick run 2: fired, asks"]


def test_a_case_with_fewer_than_three_runs_refuses() -> None:
    run = result(case("toile-quick", runs=1), case("swatch-fires"))
    assert refusals(run, CASES, CHANGED) == ["toile-quick ran 1 time, not 3"]


def test_a_run_whose_judges_were_skipped_refuses() -> None:
    skipped = case("toile-quick")
    for run in skipped["arms"]["with"]:
        run["skippedPaidGraders"] = True
    run = result(skipped, case("swatch-fires"))
    assert refusals(run, CASES, CHANGED) == [
        "toile-quick had its judges skipped by the cost ceiling"
    ]


def test_a_filtered_run_refuses_and_names_the_missing_cases() -> None:
    run = result(case("toile-quick"))
    assert refusals(run, CASES, CHANGED) == ["not in this run: swatch-fires"]


def test_a_case_no_longer_on_disk_refuses() -> None:
    run = result(*(case(n) for n in [*sorted(CASES), "old-case"]))
    assert refusals(run, CASES, CHANGED) == ["no longer a case: old-case"]


def test_a_partial_run_refuses() -> None:
    run = result()
    run["partial"], run["partialReason"] = True, "cost_ceiling"
    assert refusals(run, CASES, CHANGED) == ["the run stopped early: cost_ceiling"]


@pytest.mark.parametrize("delta", [0.0, 0.19])
def test_the_plugin_must_score_at_least_point_two_above_no_plugin(
    delta: float,
) -> None:
    run = result()
    run["aggregates"]["meanDelta"] = delta
    assert refusals(run, CASES, CHANGED) == [
        f"with the plugin the suite scores {delta:+.2f} against no plugin"
        " — it must be at least +0.20"
    ]


def test_a_run_without_the_no_plugin_arm_refuses() -> None:
    run = result()
    del run["aggregates"]["meanDelta"]
    assert refusals(run, CASES, CHANGED) == ["the run has no no-plugin arm to beat"]


def test_a_run_older_than_the_last_change_refuses() -> None:
    run = result(started="2026-10-12T08:59:59.000Z")
    assert refusals(run, CASES, CHANGED) == [
        "the run started 2026-10-12 08:59 UTC, before the last change to the "
        "skills or evals at 2026-10-12 09:00 UTC"
    ]


def test_eval_cases_are_the_folders_with_a_prompt_or_a_case_file(
    tmp_path: Path,
) -> None:
    for name, file in [("a", "prompt.md"), ("b", "case.yaml"), ("_fixtures", "x.md")]:
        (tmp_path / "evals" / name).mkdir(parents=True)
        (tmp_path / "evals" / name / file).write_text("")
    (tmp_path / "evals" / "results" / "2026").mkdir(parents=True)
    assert eval_cases(tmp_path) == {"a", "b"}


CHANGELOG = """# Changelog

## [Unreleased]

## [0.2.0] - 2026-11-01
### Added
- The Sell flow.

## [0.1.0] - 2026-10-12
### Added
- K and the Test flow.
"""


def test_changelog_entry_is_the_versions_section_body() -> None:
    assert changelog_entry(CHANGELOG, "0.1.0") == "### Added\n- K and the Test flow."
    assert changelog_entry(CHANGELOG, "0.2.0") == "### Added\n- The Sell flow."


def test_a_version_without_an_entry_has_none() -> None:
    assert changelog_entry(CHANGELOG, "0.3.0") is None
    assert changelog_entry("## [0.3.0] - 2026-12-01\n\n", "0.3.0") is None


class Git:
    """Stands in for git and gh: answers queries, records every command."""

    def __init__(self, root: Path, **answers: str) -> None:
        self.root = root
        self.calls: list[list[str]] = []
        self.answers = {
            "status": "",
            "branch": "main\n",
            "head": "abc\n",
            "upstream": "abc\n",
            "tags": "",
            "changed": "2026-10-12T09:00:00+00:00\n",
            "last": "v0.0.9\n",
            "diff": "",
            **answers,
        }

    def __call__(self, command: Sequence[str]) -> str:
        self.calls.append(list(command))
        key = {
            ("git", "status"): "status",
            ("git", "branch"): "branch",
            ("git", "tag"): "tags",
            ("git", "log"): "changed",
            ("git", "for-each-ref"): "last",
            ("git", "diff"): "diff",
        }.get((command[0], command[1]))
        if command[:2] == ["git", "rev-parse"]:
            key = "upstream" if "origin/main" in command else "head"
        return self.answers[key] if key else ""

    def wrote(self) -> list[list[str]]:
        reads = {
            "status",
            "branch",
            "rev-parse",
            "log",
            "ls-tree",
            "for-each-ref",
            "diff",
        }
        return [
            c
            for c in self.calls
            if c[1] not in reads and not (c[1] == "tag" and "-l" in c)
        ]


def make_repo(root: Path, version: str = "0.1.0") -> Path:
    for name in LICENCES:
        (root / name).write_text(f"{name} text\n")
    for skill, sources in MANIFEST.items():
        (root / SKILLS / skill).mkdir(parents=True)
        (root / SKILLS / skill / "SKILL.md").write_text(f"---\nname: {skill}\n---\n")
        for source in sources:
            (root / "method" / source).parent.mkdir(parents=True, exist_ok=True)
            (root / "method" / source).write_text("# Source\n")
    build(root)
    (root / PLUGIN_JSON).parent.mkdir(parents=True)
    (root / PLUGIN_JSON).write_text(json.dumps({"name": "7flows", "version": version}))
    (root / "CHANGELOG.md").write_text(CHANGELOG)
    for name in CASES:
        (root / "evals" / name).mkdir(parents=True)
        (root / "evals" / name / "prompt.md").write_text("")
    # The run graded `sevenflows stage`'s copy of HEAD ("abc" in the fake git).
    (root / STAGED).mkdir(parents=True)
    (root / STAGED / STAMP).write_text("abc\n")
    results = root / STAGED / "evals" / "results" / "full" / "aggregate-result.json"
    results.parent.mkdir(parents=True)
    results.write_text(json.dumps(result()))
    return results


def test_a_green_release_tags_pushes_and_attaches_one_zip_per_skill(
    tmp_path: Path,
) -> None:
    results = make_repo(tmp_path)
    git = Git(tmp_path)
    assert release(tmp_path, "0.1.0", results, git) == []
    zips = [str(tmp_path / "dist" / f"{skill}.zip") for skill in MANIFEST]
    assert git.wrote() == [
        ["git", "tag", "-a", "v0.1.0", "-m", "7 Flows 0.1.0"],
        ["git", "push", "origin", "v0.1.0"],
        [
            "gh",
            "release",
            "create",
            "v0.1.0",
            *zips,
            "--verify-tag",
            "--title",
            "7 Flows 0.1.0",
            "--notes",
            "### Added\n- K and the Test flow.",
        ],
    ]


def test_a_failing_eval_never_tags(tmp_path: Path) -> None:
    results = make_repo(tmp_path)
    results.write_text(
        json.dumps(
            result(case("toile-quick", {"fired"}, {"fired"}), case("swatch-fires"))
        )
    )
    git = Git(tmp_path)
    assert release(tmp_path, "0.1.0", results, git) == [
        "toile-quick held its must-hold checks in 1 of 3 runs, not 2"
        " (fired in runs 1, 2)"
    ]
    assert git.wrote() == []
    assert not (tmp_path / "dist").exists()


def test_a_dry_run_checks_everything_and_writes_nothing(tmp_path: Path) -> None:
    results = make_repo(tmp_path)
    git = Git(tmp_path)
    assert release(tmp_path, "0.1.0", results, git, dry_run=True) == []
    assert git.wrote() == []


@pytest.mark.parametrize(
    ("version", "answers", "refusal"),
    [
        ("1.0", {}, "1.0 is not a SemVer version (X.Y.Z)"),
        ("0.2.1", {}, "CHANGELOG.md has no entry for 0.2.1"),
        ("0.2.0", {}, "plugin.json says 0.1.0, not 0.2.0"),
        ("0.1.0", {"tags": "v0.1.0\n"}, "v0.1.0 is already tagged"),
        ("0.1.0", {"status": " M README.md\n"}, "the working tree has changes"),
        ("0.1.0", {"branch": "spike\n"}, "releases leave from main, not spike"),
        ("0.1.0", {"upstream": "def\n"}, "main is not pushed to origin"),
    ],
)
def test_the_release_refuses_what_it_cannot_ship(
    tmp_path: Path, version: str, answers: dict[str, str], refusal: str
) -> None:
    results = make_repo(tmp_path)
    git = Git(tmp_path, **answers)
    assert refusal in release(tmp_path, version, results, git)
    assert git.wrote() == []


def test_unreadable_results_are_a_refusal_not_a_crash(tmp_path: Path) -> None:
    make_repo(tmp_path)
    missing = tmp_path / "nowhere.json"
    assert release(tmp_path, "0.1.0", missing, Git(tmp_path)) == [
        f"cannot read the eval results at {missing}"
    ]


def test_the_link_references_at_the_foot_stay_out_of_the_notes() -> None:
    footed = CHANGELOG + (
        "\n[unreleased]: https://github.com/7-flows/7flows-skills/compare/v0.1.0...HEAD\n"
        "[0.1.0]: https://github.com/7-flows/7flows-skills/releases/tag/v0.1.0\n"
    )
    assert changelog_entry(footed, "0.1.0") == "### Added\n- K and the Test flow."


def test_times_from_another_zone_are_told_in_utc() -> None:
    paris = datetime.fromisoformat("2026-10-12T11:00:00+02:00")
    run = result(started="2026-10-12T08:30:00.000Z")
    assert refusals(run, CASES, paris) == [
        "the run started 2026-10-12 08:30 UTC, before the last change to the "
        "skills or evals at 2026-10-12 09:00 UTC"
    ]


def test_logging_the_readings_does_not_make_the_run_stale(tmp_path: Path) -> None:
    results = make_repo(tmp_path)
    git = Git(tmp_path)
    release(tmp_path, "0.1.0", results, git, dry_run=True)
    log = next(c for c in git.calls if c[1] == "log")
    assert ":(exclude)evals/readings" in log


def test_a_run_whose_session_errored_refuses_whatever_its_score() -> None:
    run = result()
    runs = run["cases"][0]["arms"]["with"]
    runs[1] = {**runs[1], "error": "exit 1: You've hit your limit"}
    assert refusals(run, CASES, CHANGED) == [
        "swatch-fires run 2 ended in an error: exit 1: You've hit your limit"
    ]


def test_an_errored_session_without_the_plugin_refuses_too() -> None:
    run = result()
    run["cases"][1]["arms"]["without"] = [{"score": 0.0, "error": "timed out"}] * 3
    assert refusals(run, CASES, CHANGED) == [
        "toile-quick run 1 without the plugin ended in an error: timed out",
        "toile-quick run 2 without the plugin ended in an error: timed out",
        "toile-quick run 3 without the plugin ended in an error: timed out",
    ]


def test_results_from_outside_the_staged_copy_refuse(tmp_path: Path) -> None:
    results = make_repo(tmp_path)
    elsewhere = tmp_path / "aggregate-result.json"
    elsewhere.write_text(results.read_text())
    assert release(tmp_path, "0.1.0", elsewhere, Git(tmp_path), dry_run=True) == [
        f"{elsewhere} was not run on `sevenflows stage`'s copy ({STAGED})"
    ]


@pytest.mark.parametrize("stamp", [None, "older\n"])
def test_a_staged_copy_that_is_not_head_refuses(
    tmp_path: Path, stamp: str | None
) -> None:
    results = make_repo(tmp_path)
    if stamp is None:
        (tmp_path / STAGED / STAMP).unlink()
    else:
        (tmp_path / STAGED / STAMP).write_text(stamp)
    assert release(tmp_path, "0.1.0", results, Git(tmp_path), dry_run=True) == [
        "the staged copy is not HEAD's plugins, evals and method:"
        " stage again and re-run"
    ]


@pytest.mark.parametrize("heading", ["## [0.1.0] - unreleased", "## [0.1.0]"])
def test_the_tagged_changelog_dates_the_release(tmp_path: Path, heading: str) -> None:
    """the tag carries the CHANGELOG as it is: an undated entry would ship undated"""
    results = make_repo(tmp_path)
    log = tmp_path / "CHANGELOG.md"
    log.write_text(log.read_text().replace("## [0.1.0] - 2026-10-12", heading))
    assert release(tmp_path, "0.1.0", results, Git(tmp_path), dry_run=True) == [
        "CHANGELOG.md does not date 0.1.0:"
        " write `## [0.1.0] - YYYY-MM-DD` before tagging"
    ]


# C22's edge: a release that changes no graded text since the last tag needs no run.
def test_a_release_with_no_graded_change_ships_without_a_run(tmp_path: Path) -> None:
    make_repo(tmp_path)
    git = Git(tmp_path)
    assert release(tmp_path, "0.1.0", None, git, dry_run=True) == []
    diff = next(c for c in git.calls if c[1] == "diff")
    assert diff[2:4] == ["--name-only", "v0.0.9"]
    assert {str(SKILLS), "method", "evals", ":(exclude)evals/readings"} <= set(diff)


def test_a_release_with_graded_changes_needs_a_run(tmp_path: Path) -> None:
    make_repo(tmp_path)
    git = Git(tmp_path, diff="method/test/toile.md\n")
    assert release(tmp_path, "0.1.0", None, git, dry_run=True) == [
        "the skill, method or eval text changed since v0.0.9"
        " (method/test/toile.md): give an eval run's --results"
    ]


def test_a_first_release_needs_a_run(tmp_path: Path) -> None:
    make_repo(tmp_path)
    git = Git(tmp_path, last="")
    assert release(tmp_path, "0.1.0", None, git, dry_run=True) == [
        "no earlier release to compare with: give an eval run's --results"
    ]


def test_a_with_only_must_hold_check_counts_though_unscored() -> None:
    # The runner leaves `fired` (a with-only grader) out of the score; C22 still
    # holds it: the right skill must fire.
    unscored = case("toile-quick")
    for run in unscored["arms"]["with"]:
        run["graders"][0] = {"name": "fired", "passed": False, "scored": False}
    run = result(unscored, case("swatch-fires"))
    assert refusals(run, CASES, CHANGED) == [
        "toile-quick held its must-hold checks in 0 of 3 runs, not 2"
        " (fired in runs 1, 2, 3)"
    ]
    assert shortfalls(run)[0] == "toile-quick run 1: fired"


def test_an_unscored_judged_check_stays_out_of_the_must_hold() -> None:
    unscored = case("toile-quick")
    for run in unscored["arms"]["with"]:
        run["graders"][1] = {"name": "asks", "passed": False, "scored": False}
    run = result(unscored, case("swatch-fires"))
    assert refusals(run, CASES, CHANGED) == []
