# Bug-fix benchmark scoring rule

This synthetic experiment compares two coding agents on the same twelve assigned bug fixes, `fix-01` through `fix-12`. Each gets one attempt per fix.

A `pass` means all tests passed before the deadline. A `fail` means the attempt finished with at least one failing test. A `timeout` means the attempt reached the deadline without a result.

Score each agent by dividing passes by all assigned fixes. Both failures and timeouts earn zero. The higher score wins this batch. Equal scores are a tie. A missing attempt record needs investigation before scoring.
