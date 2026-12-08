"""Shared fixtures: plain virtual environments, made the way students make them.

A student's lab folder gets its .venv from the venv module and its packages from pip and the folder's
requirements.txt (no uv on their machines). The gates run the apps and the final stages the same way,
on the oldest Python the apps declare and on the newest release (support.MIN_PYTHON, NEWEST_PYTHON).
Only the interpreters come from uv, which finds each one or downloads it first.
"""

import hashlib
import os
from collections.abc import Callable
from pathlib import Path

import pytest

from support import run

Version = tuple[int, int]


@pytest.fixture(scope="session")
def python_of(tmp_path_factory: pytest.TempPathFactory) -> Callable[[Version], str]:
    """The path of a CPython interpreter of a minor version."""
    found: dict[Version, str] = {}

    def find(version: Version) -> str:
        if version not in found:
            text = ".".join(map(str, version))
            cwd = tmp_path_factory.mktemp("find-python")
            result = run(["uv", "python", "find", text], cwd)
            if result.returncode != 0:
                installed = run(["uv", "python", "install", text], cwd)
                assert installed.returncode == 0, installed.stdout + installed.stderr
                result = run(["uv", "python", "find", text], cwd)
            assert result.returncode == 0, result.stdout + result.stderr
            found[version] = result.stdout.strip()
        return found[version]

    return find


@pytest.fixture(scope="session")
def venv_python(
    tmp_path_factory: pytest.TempPathFactory, python_of: Callable[[Version], str]
) -> Callable[[Path, Version], Path]:
    """The Python of a venv that only the venv module and pip made, with a requirements file
    installed: one per requirements file and Python version."""
    made: dict[tuple[str, Version], Path] = {}

    def python_for(requirements: Path, version: Version) -> Path:
        key = (hashlib.sha256(requirements.read_bytes()).hexdigest(), version)
        if key not in made:
            venv = tmp_path_factory.mktemp("pip-venv")
            created = run([python_of(version), "-m", "venv", str(venv)], venv)
            assert created.returncode == 0, created.stdout + created.stderr
            python = venv / ("Scripts/python.exe" if os.name == "nt" else "bin/python")
            actual = run([str(python), "-c", "import sys; print(sys.version_info[:2])"], venv)
            assert actual.stdout.strip() == str(version), actual.stdout + actual.stderr
            pip = [str(python), "-m", "pip", "install", "--disable-pip-version-check", "-q"]
            installed = run([*pip, "-r", str(requirements)], venv)
            assert installed.returncode == 0, installed.stdout + installed.stderr
            made[key] = python
        return made[key]

    return python_for
