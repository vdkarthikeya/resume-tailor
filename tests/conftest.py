"""Test isolation: no test may ever reach the real Google tracker.

tracker.webhook_cfg() reads tracker_config.json, which holds the real Apps Script
webhook. Tests that only patched tracker.google_ready still reached it through
log_application(), so every pytest run added fake rows to the real sheet and
fake PDFs to the real Drive folder (Dec 11, 2026). This fixture runs for every
test and only accepts a webhook on 127.0.0.1, which is what test_track_webhook
starts for itself.
"""
import os

import pytest


@pytest.fixture(autouse=True)
def never_touch_the_real_tracker(monkeypatch):
    import tracker

    def local_test_webhook_only():
        url = os.environ.get("TRACKER_WEBHOOK_URL", "")
        if url.startswith("http://127.0.0.1"):
            return {"url": url, "token": os.environ.get("TRACKER_TOKEN", "")}
        return None

    monkeypatch.setattr(tracker, "webhook_cfg", local_test_webhook_only)
