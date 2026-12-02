import subprocess
from importlib.metadata import version


def test_version_matches_installed_package() -> None:
    result = subprocess.run(
        ["patchvouch", "--version"], capture_output=True, text=True, check=True
    )
    assert result.stdout.strip() == f"patchvouch {version('patchvouch')}"


def test_help_describes_current_scope() -> None:
    result = subprocess.run(
        ["patchvouch", "--help"], capture_output=True, text=True, check=True
    )
    assert "Provider workflows are in development" in result.stdout


def test_unimplemented_workflow_is_rejected() -> None:
    result = subprocess.run(["patchvouch", "run"], capture_output=True, text=True)
    assert result.returncode == 2
    assert "run" in result.stderr
