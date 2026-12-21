#!/usr/bin/env python3
"""r3set-crab script: removes Headcrab/SLSsteam even when marker files are missing, keeps config."""

import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO_ROOT / "src"))

from utils.headcrab_reset import RESET2VANILLA_SCRIPT


class HeadcrabResetTest(unittest.TestCase):
    def test_removes_headcrab_and_keeps_config(self):
        with tempfile.TemporaryDirectory() as tmp:
            home = Path(tmp)
            steam = home / ".steam" / "steam"
            (steam / "ubuntu12_32").mkdir(parents=True)
            for name in ("steam.sh", "client.sh", "steam.cfg", ".steam-enable-steamrt64-client"):
                (steam / name).write_text("x")
            # No .steam-disable-steamrt64-client: upstream reset2vanilla.sh aborted right here.
            os.chmod(steam / "steam.sh", 0o555)
            (steam / "steamapps").mkdir()
            sls = home / ".local" / "share" / "SLSsteam"
            sls.mkdir(parents=True)
            (sls / "SLSsteam.so").write_text("x")
            cfg = home / ".config" / "SLSsteam" / "plugins"
            cfg.mkdir(parents=True)
            (cfg.parent / "config.yaml").write_text("AdditionalApps:\n")
            (home / ".headcrab").mkdir()

            bin_dir = home / "bin"
            bin_dir.mkdir()
            (bin_dir / "steam").write_text('#!/bin/sh\necho "$@" > "$HOME/steam_called"\n')
            os.chmod(bin_dir / "steam", 0o755)

            env = dict(os.environ, HOME=str(home), PATH=f"{bin_dir}{os.pathsep}{os.environ['PATH']}")
            res = subprocess.run([shutil.which("bash") or "bash", "-c", RESET2VANILLA_SCRIPT],
                                 env=env, capture_output=True, text=True, timeout=60)
            self.assertEqual(res.returncode, 0, res.stdout + res.stderr)

            for name in ("steam.sh", "client.sh", "steam.cfg", ".steam-enable-steamrt64-client"):
                self.assertFalse((steam / name).exists(), name)
            self.assertFalse(sls.exists())
            self.assertFalse((home / ".headcrab").exists())
            self.assertTrue((steam / "steamapps").exists())
            self.assertTrue((cfg.parent / "config.yaml").exists())
            self.assertTrue(cfg.exists())
            self.assertEqual((home / "steam_called").read_text().strip(), "-exitsteam")


if __name__ == "__main__":
    result = unittest.main(exit=False).result
    if not result.wasSuccessful():
        print("[FAIL] test_headcrab_reset")
        sys.exit(1)
