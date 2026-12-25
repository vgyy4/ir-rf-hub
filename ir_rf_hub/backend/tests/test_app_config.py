"""Checks on the App's config.yaml that nothing else would catch before a
real backup runs on a real Home Assistant.
"""

from __future__ import annotations

import re
from pathlib import Path

import pytest

APP_DIR = Path(__file__).resolve().parents[2]


@pytest.mark.parametrize("key", ["backup_pre", "backup_post"])
def test_backup_command_exists_in_the_container(key: str) -> None:
    # Supervisor runs these inside the container with /app as the working
    # directory, and the Dockerfile copies rootfs/ to /: a source-tree path
    # such as rootfs/backup_pre.sh does not exist there (exit code 127).
    config = (APP_DIR / "config.yaml").read_text(encoding="utf-8")
    match = re.search(rf"^{key}: (\S+)$", config, re.MULTILINE)
    assert match is not None
    command = match.group(1)
    assert command.startswith("/")
    assert (APP_DIR / "rootfs" / command.lstrip("/")).is_file()
