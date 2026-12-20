MATCH START COORDINATION TUNING
================================

Applied conservative startup-latency changes:
- Squad peer coordination maximum wait: 10s -> 6s (exits earlier as soon as all expected peers are present).
- Team creation settle wait: 0.2s -> 0.1s.
- Ready settle wait: 0.1s -> 0.05s.
- Invite-cycle wait: 0.2s -> 0.1s.

Intentionally unchanged:
- Match-start request pacing / 3-second coordinator guard.
- Network protocol timeouts, search timeouts, reconnect behavior, and server-side pacing.
These are retained to avoid duplicate requests, failed starts, or unstable sessions.

Runtime account/device/token JSON files are not included in this source ZIP. Restore your own private runtime data locally if needed; do not publish credentials or device identifiers.

Validation:
- Python source syntax compilation.
- Offline stability test.
