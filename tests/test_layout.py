"""The repo is the marketplace; only plugins/7flows ships (factory C8)."""

import json
from pathlib import Path

from sevenflows.layout import PLUGIN, SKILLS, stage

ROOT = Path(__file__).parent.parent


def test_the_marketplace_ships_the_plugin_folder_only() -> None:
    market = json.loads((ROOT / ".claude-plugin" / "marketplace.json").read_text())
    assert [p["source"] for p in market["plugins"]] == [f"./{PLUGIN.as_posix()}"]


def test_the_plugin_folder_holds_runtime_files_only() -> None:
    shipped = sorted(p.name for p in (ROOT / PLUGIN).iterdir())
    assert shipped == [".claude-plugin", "skills"]


def test_pi_finds_the_skills_through_the_package_manifest() -> None:
    package = json.loads((ROOT / "package.json").read_text())
    assert package["pi"]["skills"] == [f"./{SKILLS.as_posix()}"]
    assert (ROOT / SKILLS / "7flows" / "SKILL.md").is_file()


def test_stage_copies_the_plugin_and_its_evals_into_one_eval_root(
    tmp_path: Path,
) -> None:
    (tmp_path / PLUGIN / ".claude-plugin").mkdir(parents=True)
    (tmp_path / PLUGIN / ".claude-plugin" / "plugin.json").write_text("{}")
    (tmp_path / SKILLS / "7flows").mkdir(parents=True)
    (tmp_path / SKILLS / "7flows" / "SKILL.md").write_text("K\n")
    (tmp_path / "evals" / "case" / "graders").mkdir(parents=True)
    (tmp_path / "evals" / "case" / "prompt.md").write_text("hi\n")
    (tmp_path / "evals" / "results" / "old").mkdir(parents=True)

    staged = stage(tmp_path)

    assert staged == tmp_path / "build" / "eval" / "7flows"
    assert (staged / ".claude-plugin" / "plugin.json").read_text() == "{}"
    assert (staged / "skills" / "7flows" / "SKILL.md").read_text() == "K\n"
    assert (staged / "evals" / "case" / "prompt.md").read_text() == "hi\n"
    # Past results stay where they are; a staged copy would grow every run.
    assert not (staged / "evals" / "results").exists()
    # The runner refuses symlinked roots, so everything is a real copy.
    assert not any(p.is_symlink() for p in staged.rglob("*"))


def test_stage_replaces_a_stale_staged_root(tmp_path: Path) -> None:
    (tmp_path / SKILLS / "7flows").mkdir(parents=True)
    (tmp_path / PLUGIN / ".claude-plugin").mkdir(parents=True)
    (tmp_path / "evals").mkdir()
    old = tmp_path / "build" / "eval" / "7flows" / "skills" / "gone"
    old.mkdir(parents=True)
    stage(tmp_path)
    assert not old.exists()
