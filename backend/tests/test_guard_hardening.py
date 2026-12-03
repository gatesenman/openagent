"""Guards for tool-output classification and output validation.

Standalone unittest file (no FastAPI / pytest required).
"""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from app.agent.tool_guard import ErrorClass, GuardAction, ToolOutputGuard
from app.agent.validators import OutputValidator

class TestErrnoClassification(unittest.TestCase):
    def test_uppercase_errno_codes_classified_despite_lowercasing(self) -> None:
        """OS errno tokens are usually uppercase; classification lowercases the output first."""
        guard = ToolOutputGuard()
        perm = guard.check("shell_exec", {"cmd": "cat /etc/shadow"}, "cat: /etc/shadow: EACCES", 1)
        self.assertEqual(perm.action, GuardAction.STOP_WITH_MESSAGE)
        self.assertIn("Permission denied", perm.message)

        missing = guard.check("file_read", {"path": "/nope"}, "open: ENOENT", 1)
        self.assertEqual(missing.action, GuardAction.RETRY_WITH_HINT)
        self.assertIn("not found", missing.hint.lower())

        timeout = guard._classify_error("read: ETIMEDOUT", 1)
        self.assertEqual(timeout, ErrorClass.TIMEOUT)

        refused = guard._classify_error("dial: ECONNREFUSED", 1)
        self.assertEqual(refused, ErrorClass.TRANSIENT_FAILURE)


if __name__ == "__main__":
    unittest.main()
