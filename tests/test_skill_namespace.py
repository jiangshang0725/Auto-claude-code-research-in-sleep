"""Exercise the public namespace at package discovery and project installation."""

import os
import re
import shutil
import subprocess
from pathlib import Path

import pytest


ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT / "skills"
PACKS = (SKILLS, *sorted(SKILLS.glob("skills-codex*")))


def test_all_public_skill_ids_match_prefixed_directories():
    public_ids = {path.parent.name for path in SKILLS.glob("*/SKILL.md")}
    for pack in PACKS:
        for path in pack.glob("*/SKILL.md"):
            header = path.read_text(encoding="utf-8-sig").split("---", 2)[1]
            match = re.search(r"^name:[ \t]*[\"']?([\w-]+)[\"']?\s*$", header, re.M)
            assert match and match[1] == path.parent.name, path
            assert match[1] in public_ids and len(match[1]) <= 64, path
            assert re.fullmatch(r"aris-[a-z0-9]+(?:-[a-z0-9]+)*", match[1]), path
            for child in re.findall(r"\bSkill\(([\w-]+)\)", header):
                assert f"aris-{child}" not in public_ids, (path, child)


@pytest.mark.parametrize("platform", ["codex", "claude", "copilot"])
def test_project_install_preserves_unmanaged_short_name(tmp_path, platform):
    windows = os.name == "nt"
    if windows and platform == "copilot":
        pytest.skip("the Copilot project installer uses Bash")
    project = tmp_path / "project"
    scope = {"codex": ".agents", "claude": ".claude", "copilot": ".github"}[platform]
    target = project / scope / "skills"
    foreign = target / "paper-plan" / "SKILL.md"
    foreign.parent.mkdir(parents=True)
    foreign.write_text("local skill\n", encoding="utf-8")
    installed = target / "aris-paper-plan" / "SKILL.md"
    profile = tmp_path / "user"
    profile.mkdir()
    env = {**os.environ, "HOME": str(profile), "USERPROFILE": str(profile)}
    if windows:
        shell = shutil.which("pwsh") or shutil.which("powershell")
        assert shell
        command = [shell, "-NoProfile", "-File", str(ROOT / "tools/install_aris.ps1"),
                   "-ProjectPath", str(project), "-Platform", platform, "-Quiet", "-NoDoc"]
        install, reconcile, uninstall = ["-Skills", "aris-paper-plan"], ["-Reconcile"], ["-Uninstall"]
    else:
        script = {"codex": "install_aris_codex.sh", "claude": "install_aris.sh",
                  "copilot": "install_aris_copilot.sh"}[platform]
        command = ["bash", str(ROOT / "tools" / script), str(project), "--aris-repo", str(ROOT),
                   "--quiet", "--no-doc"]
        install, reconcile, uninstall = ["--skills", "aris-paper-plan"], ["--reconcile"], ["--uninstall"]
    for options in (install, reconcile, uninstall):
        subprocess.run([*command, *options], env=env, check=True, capture_output=True)
        assert foreign.read_text(encoding="utf-8") == "local skill\n"
        assert installed.exists() == (options != uninstall)
    assert (profile / ".aris/repo").is_file()
