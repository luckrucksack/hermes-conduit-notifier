### Fixes

- `pytest tests` in one invocation no longer fails in files the change never
  touched. A report's candidate list (`pulse._start_report_run`) and memory's
  run (`pulse._maybe_memory`) are threads of their own, and a test cleans up
  with `join(5)`: on a loaded machine the run is still going when the test ends,
  and it then works on through the next file's monkeypatched home, host and
  model. The shared fixtures now end every thread Pulse holds at module level
  (the loop, the report's candidate list, memory's run), waited for by the names
  `pulse.py` gives them, since a test that swaps the handle for `None` puts it
  out of reach. A run that still won't end names the file that left it going.
- A test that stops Pulse's loop no longer stops the next test's runs.
  `pulse.stop()` sets the module-level `_stop`, and the memory run a later test
  starts takes that event, so it ended on arrival. The fixtures clear it once
  the threads are in.
- `tests/test_pulse_isolation_a_leaves.py` and
  `tests/test_pulse_isolation_b_checks.py` are the regression: run together, the
  first leaves both behind and the second fails on them.
