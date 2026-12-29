from pathlib import Path
import runpy
import subprocess
import unittest
from unittest.mock import patch

ping = runpy.run_path(str(Path(__file__).resolve().parents[1] / "quick_ping.py.py"))


class PingInputTests(unittest.TestCase):
    @patch("subprocess.run")
    def test_reject_options_and_non_hosts(self, run):
        for value in ["", "-n", "two hosts", "host&extra", "255.0.0.999", "invalid/name"]:
            with patch("builtins.input", return_value=value):
                self.assertEqual(ping["single_ping"](), 2)
        run.assert_not_called()

    @patch("subprocess.run")
    @patch("builtins.input", return_value="192.0.2.1")
    def test_fixed_argument_list_and_timeout(self, prompt, run):
        run.return_value.returncode = 0
        with patch("platform.system", return_value="Windows"):
            self.assertEqual(ping["single_ping"](), 0)
            run.assert_called_once_with(["ping", "-n", "1", "192.0.2.1"],
                                        shell=False, timeout=10, check=False)
        run.side_effect = subprocess.TimeoutExpired("ping", 10)
        self.assertEqual(ping["single_ping"](), 2)
