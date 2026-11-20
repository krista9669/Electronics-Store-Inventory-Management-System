# Post-Submission Changelog

Record project changes made after the original submission here. Keep entries
newest-first and include the date, feature or fix, and a short description.

## 2026-11-20

- **Authentication security:** Added a 14-hour account lock after three
  consecutive failed login attempts; successful login resets the counter.
- **Change tracking:** Added a persistent audit trail for application data
  changes, recording the actor, UTC timestamp, action, entity, and change
  details in the configured database and `change_history.csv`.
