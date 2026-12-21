# Post-Submission Changelog

Record project changes made after the original submission here. Keep entries
newest-first and include the date, feature or fix, and a short description.
Record changes from the individual continuation here; do not reattribute the
original Team 9 submission.

## 2026-12-21

- **Overview and Recent Activity:** Expanded Overview into a booklet-style
  guide for Inventory, Purchase Orders, and Reports. Added a live Recent
  Activity feed backed by `GET /api/dashboard/recent-activity`; supported
  changes appear in the feed, which refreshes after mutations and periodically
  while visible.
- **Inventory browsing:** Improved the search dropdown and component
  suggestions, including supplier and branch details. Added supplier and
  branch filters. During an active search, matching component rows stay visible
  while summary cards, charts, low-stock alerts, filters, and management
  actions are hidden to keep attention on the results.
- **Page-specific help:** Added a floating **Need help?** control with
  different guidance for the Inventory, Purchase Orders, and Reports pages.
- **Guided website tour:** Added a role-aware, step-by-step tour that explains
  the Overview and the components of Inventory, Purchase Orders, and Reports.
  The tour includes a spotlight, progress, Previous/Next/Skip controls, and
  returns to Overview when completed or exited.
- **Session-navigation experience:** Removed the visible session-check screen
  and prevented the sign-in form from flashing during navigation. The browser
  caches only a role hint in tab session storage; the server-side session
  cookie remains authoritative, and the cached hint is cleared on logout or
  an unauthorized response.
- **Documentation:** Expanded `README.md` with user workflows, role and
  permission details, API routes and examples, configuration, deployment,
  persistence, testing, and troubleshooting guidance.

## 2026-11-20

- **Authentication security:** Added a 14-hour account lock after three
  consecutive failed login attempts; successful login resets the counter.
- **Change tracking:** Added a persistent audit trail for application data
  changes, recording the actor, UTC timestamp, action, entity, and change
  details in the configured database and `change_history.csv`.