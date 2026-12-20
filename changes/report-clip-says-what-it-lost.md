### Fixes

- A workstream's report is no longer cut in silence. The store kept 2,000
  characters of it and ended on an ellipsis, so a report that lost its closing
  section read as the whole one. It keeps 8,000 now, and a report past that ends
  with a note saying how much was kept and where the rest is.
- Reading a workstream gives its report as it was written, line breaks and all.
  It arrived as one squashed paragraph, and a report past what the store kept
  came with nothing saying it had been cut: `result_clipped` now says so, and
  the card the Work panel draws says the same at its own cut.
- A line in the coordinator's notes marked `[keep:...]` is no longer dropped by
  a `replace` or a `clear`. The plugin reads that line, so the change is refused
  and the key named.
