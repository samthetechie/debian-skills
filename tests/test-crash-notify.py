#!/usr/bin/python3

import io
import runpy
import unittest
from concurrent.futures import Future, ThreadPoolExecutor
from contextlib import redirect_stderr
from pathlib import Path
from threading import BoundedSemaphore, Event

ROOT = Path(__file__).resolve().parents[1]
MODULE = runpy.run_path(
    str(ROOT / "debian/scripts/crash-notify.py")
)
callback = MODULE["notification_done"]


class NotificationTests(unittest.TestCase):

    def test_worker_completion(self):
        for outcome in ("success", "failure", "cancelled"):
            with self.subTest(outcome=outcome):
                slots = BoundedSemaphore(1)
                self.assertTrue(slots.acquire(blocking=False))
                future = Future()

                if outcome == "success":
                    future.set_result(None)
                elif outcome == "failure":
                    future.set_exception(RuntimeError("Test failure"))
                else:
                    future.cancel()

                stderr = io.StringIO()

                with redirect_stderr(stderr):
                    callback(future, slots)

                self.assertTrue(slots.acquire(blocking=False))
                self.assertFalse(slots.acquire(blocking=False))

                if outcome == "failure":
                    self.assertIn("Test failure", stderr.getvalue())

    def test_bounded_capacity(self):
        slots = BoundedSemaphore(4)
        release = Event()
        accepted = 0
        suppressed = 0

        with ThreadPoolExecutor(max_workers=4) as pool:
            try:
                for _ in range(1000):
                    if not slots.acquire(blocking=False):
                        suppressed += 1
                        continue

                    future = pool.submit(release.wait)
                    future.add_done_callback(
                        lambda f: callback(f, slots)
                    )
                    accepted += 1

                self.assertEqual(accepted, 4)
                self.assertEqual(suppressed, 996)
            finally:
                release.set()

        for _ in range(4):
            self.assertTrue(slots.acquire(blocking=False))

        self.assertFalse(slots.acquire(blocking=False))


if __name__ == "__main__":
    unittest.main(verbosity=2)
