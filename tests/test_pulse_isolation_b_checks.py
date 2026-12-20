"""Nothing an earlier file left is still going when a test starts.

A run that outlives its test works on through this file's monkeypatched home,
host and model; a stop event an earlier file set ends this file's memory run
on arrival. Both are the harness's to end (tests/conftest.py)."""

import threading

from test_pulse import pulse

PULSE_THREADS = ("conduit-pulse", "conduit-pulse-report", "conduit-pulse-memory")


def test_no_pulse_run_from_an_earlier_file_is_still_going():
    going = sorted(thread.name for thread in threading.enumerate()
                   if thread.name in PULSE_THREADS and thread.is_alive())
    assert going == [], f"Pulse runs an earlier file left going: {going}"


def test_no_stop_from_an_earlier_file_is_left_standing():
    assert not pulse._stop.is_set(), "an earlier file left Pulse stopped: a run started now ends on arrival"
