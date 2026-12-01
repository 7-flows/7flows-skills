"""The repo is the marketplace; only plugins/7flows ships (factory C8)."""

import json
import subprocess
from pathlib import Path

import pytest

from sevenflows.layout import PLUGIN, SKILLS, STAGED, STAMP, head_stamp, stage

ROOT = Path(__file__).parent.parent


def test_the_marketplace_ships_the_plugin_folder_only() -> None:
    market = json.loads((ROOT / ".claude-plugin" / "marketplace.json").read_text())
    assert [p["source"] for p in market["plugins"]] == [f"./{PLUGIN.as_posix()}"]


def test_the_plugin_folder_holds_runtime_files_only() -> None:
    tracked = subprocess.run(
        ["git", "-C", str(ROOT), "ls-files", PLUGIN.as_posix()],
        check=True,
        capture_output=True,
        text=True,
    ).stdout.splitlines()
    top = {Path(f).relative_to(PLUGIN).parts[0] for f in tracked}
    assert top == {".claude-plugin", "skills"}


def test_pi_finds_the_skills_through_the_package_manifest() -> None:
    package = json.loads((ROOT / "package.json").read_text())
    assert package["pi"]["skills"] == [f"./{SKILLS.as_posix()}"]
    assert (ROOT / SKILLS / "7flows" / "SKILL.md").is_file()


def git(root: Path, *args: str) -> str:
    return subprocess.run(
        ["git", "-C", str(root), *args], check=True, capture_output=True, text=True
    ).stdout.strip()


def repo(root: Path) -> Path:
    (root / PLUGIN / ".claude-plugin").mkdir(parents=True)
    (root / PLUGIN / ".claude-plugin" / "plugin.json").write_text("{}")
    (root / SKILLS / "7flows").mkdir(parents=True)
    (root / SKILLS / "7flows" / "SKILL.md").write_text("K\n")
    (root / "evals" / "case" / "graders").mkdir(parents=True)
    (root / "evals" / "case" / "prompt.md").write_text("hi\n")
    (root / "method").mkdir()
    (root / "method" / "k.md").write_text("K\n")
    (root / ".gitignore").write_text("build/\nevals/results/\n")
    git(root, "init", "-q")
    git(root, "add", "-A")
    git(root, "-c", "user.name=t", "-c", "user.email=t@t", "commit", "-qm", "c")
    return root


def test_stage_copies_the_plugin_and_its_evals_into_one_eval_root(
    tmp_path: Path,
) -> None:
    repo(tmp_path)
    (tmp_path / "evals" / "results" / "old").mkdir(parents=True)

    staged = stage(tmp_path)

    assert staged == tmp_path / STAGED
    assert (staged / ".claude-plugin" / "plugin.json").read_text() == "{}"
    assert (staged / "skills" / "7flows" / "SKILL.md").read_text() == "K\n"
    assert (staged / "evals" / "case" / "prompt.md").read_text() == "hi\n"
    # The repo's own results folder is not graded content.
    assert not (staged / "evals" / "results" / "old").exists()
    # The runner refuses symlinked roots, so everything is a real copy.
    assert not any(p.is_symlink() for p in staged.rglob("*"))


def commit(root: Path) -> None:
    git(root, "add", "-A")
    git(root, "-c", "user.name=t", "-c", "user.email=t@t", "commit", "-qm", "c")


def stamp_now(root: Path) -> str:
    return head_stamp(lambda command: git(root, *command[1:]) + "\n")


def test_stage_stamps_the_copy_with_heads_graded_trees(tmp_path: Path) -> None:
    repo(tmp_path)
    trees = git(tmp_path, "rev-parse", "HEAD:plugins", "HEAD:method")
    evals = git(tmp_path, "ls-tree", "HEAD", "evals/")
    assert (stage(tmp_path) / STAMP).read_text() == f"{trees}\n{evals}\n"


# C22: the readings are written after the run, about it; committing one must
# not make the run's copy stale, while any graded change must.
def test_a_reading_committed_after_the_run_leaves_the_stamp(tmp_path: Path) -> None:
    repo(tmp_path)
    (tmp_path / "evals" / "readings").mkdir()
    (tmp_path / "evals" / "readings" / "v0.1.0.md").write_text("draft\n")
    staged = stage(tmp_path)  # an uncommitted draft reading does not block the run
    assert not (staged / "evals" / "readings").exists()
    (tmp_path / "evals" / "readings" / "v0.1.0.md").write_text(
        "- case run 2: misread — x\n"
    )
    commit(tmp_path)
    assert stamp_now(tmp_path) == (staged / STAMP).read_text()


@pytest.mark.parametrize(
    "graded", ["evals/case/prompt.md", "method/k.md", f"{SKILLS}/7flows/SKILL.md"]
)
def test_any_graded_change_moves_the_stamp(tmp_path: Path, graded: str) -> None:
    repo(tmp_path)
    staged = stage(tmp_path)
    (tmp_path / graded).write_text("changed\n")
    commit(tmp_path)
    assert stamp_now(tmp_path) != (staged / STAMP).read_text()


def test_stage_refuses_uncommitted_changes_to_what_is_graded(tmp_path: Path) -> None:
    repo(tmp_path)
    (tmp_path / SKILLS / "7flows" / "SKILL.md").write_text("K, edited\n")
    with pytest.raises(ValueError, match="commit them first"):
        stage(tmp_path)


def test_stage_replaces_stale_content_and_keeps_earlier_results(tmp_path: Path) -> None:
    repo(tmp_path)
    stage(tmp_path)  # the copy the results below were graded on
    old = tmp_path / STAGED / "skills" / "gone"
    old.mkdir(parents=True)
    run = tmp_path / STAGED / "evals" / "results" / "full" / "aggregate-result.json"
    run.parent.mkdir(parents=True)
    run.write_text("{}")
    stage(tmp_path)
    assert not old.exists()
    # A re-run stages again; the full run it completes must survive that.
    assert run.read_text() == "{}"


# A re-stage keeps results only for the content they graded: a newer stamp over
# older results would certify what no run saw.
def test_after_a_graded_change_stage_refuses_to_keep_older_results(
    tmp_path: Path,
) -> None:
    repo(tmp_path)
    staged = stage(tmp_path)
    run = staged / "evals" / "results" / "full" / "aggregate-result.json"
    run.parent.mkdir(parents=True)
    run.write_text("{}")
    stamp = (staged / STAMP).read_text()
    (tmp_path / "evals" / "case" / "prompt.md").write_text("changed\n")
    commit(tmp_path)
    with pytest.raises(ValueError, match="graded another copy"):
        stage(tmp_path)
    assert run.read_text() == "{}" and (staged / STAMP).read_text() == stamp


def test_results_without_a_stamp_are_not_kept(tmp_path: Path) -> None:
    repo(tmp_path)
    run = tmp_path / STAGED / "evals" / "results" / "full" / "aggregate-result.json"
    run.parent.mkdir(parents=True)
    run.write_text("{}")
    with pytest.raises(ValueError, match="graded another copy"):
        stage(tmp_path)


def test_only_the_top_level_results_and_readings_stay_out_of_the_copy(
    tmp_path: Path,
) -> None:
    repo(tmp_path)
    for folder in ("readings", "results"):
        (tmp_path / "evals" / "case" / folder).mkdir()
        (tmp_path / "evals" / "case" / folder / "fixture.md").write_text("x\n")
    git(tmp_path, "add", "-f", "-A")
    git(tmp_path, "-c", "user.name=t", "-c", "user.email=t@t", "commit", "-qm", "c")
    staged = stage(tmp_path)
    assert (staged / "evals" / "case" / "readings" / "fixture.md").is_file()
    assert (staged / "evals" / "case" / "results" / "fixture.md").is_file()


def test_a_c22_rerun_stages_again_after_the_reading_and_keeps_the_full_run(
    tmp_path: Path,
) -> None:
    repo(tmp_path)
    staged = stage(tmp_path)
    run = staged / "evals" / "results" / "full" / "aggregate-result.json"
    run.parent.mkdir(parents=True)
    run.write_text("{}")
    (tmp_path / "evals" / "readings").mkdir()
    reading = tmp_path / "evals" / "readings" / "v0.1.0.md"
    reading.write_text("- case run 2: misread — x\n")
    commit(tmp_path)
    stage(tmp_path)
    assert run.read_text() == "{}"
