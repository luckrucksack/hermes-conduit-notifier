"""What one file leaves behind for the next: a report's candidate list still
going when the test that started it ends, and the loop's stop event, set when
the harness stops a loop a test started. tests/test_pulse_isolation_b_checks.py is
where both land."""

import time

from test_pulse import pulse
from test_pulse_candidates import Llm
from test_pulse_followup import live  # noqa: F401 - the fixture a Pulse test takes

SLOW_S = 6.0  # longer than the 5s a test joins a run for (test_pulse_quiet.py:88)


class Slow(Llm):
    """Hermes's model access, slow on its first call: slower than the join."""

    def complete_structured(self, **kwargs):
        if not self.calls:
            time.sleep(SLOW_S)
        return super().complete_structured(**kwargs)


def test_a_test_that_starts_the_loop(live):
    pulse.register(pulse._ctx)
    assert pulse._thread is not None and pulse._thread.is_alive()


def test_a_report_run_slower_than_the_join_outlives_its_test(live, monkeypatch):
    live.store.set("time_zone", "UTC")
    live.store.set("daily_report", True)
    live.store.set("report_time", time.strftime("%H:%M", time.gmtime(time.time() - 120)))  # a report due
    monkeypatch.setattr(pulse._ctx, "llm", Slow(), raising=False)
    monkeypatch.setattr(pulse, "_report_thread", None)
    monkeypatch.setattr(pulse, "_maybe_memory", lambda *args: None)
    pulse.tick()
    thread = pulse._report_thread
    assert thread is not None
    thread.join(5)
    assert thread.is_alive()  # the join did not wait it out: it runs on past this test
