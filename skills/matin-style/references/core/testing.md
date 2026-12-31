# Testing

- When fixing a bug, add a regression test that fails without the fix and passes with it. Why: proves the fix and stops the bug from coming back.
- After implementing a feature, always test it end to end with Playwright at desktop, tablet, and mobile viewport sizes. Why: features often break only at one screen size.
- Unit-test business logic, and write integration tests against a real database running in a container (for example Testcontainers). Why: mocks of the database hide real query and mapping bugs.
- Name tests after the behavior they expect. Why: a failing test explains itself.
  Example: `ReturnsNotFound_WhenUserDoesNotExist`
- Fix or quarantine a flaky test as soon as it is noticed. Why: flaky tests teach everyone to ignore red builds.
- CI builds, lints, and tests every merge request, and it must be green before merging. Why: broken code never reaches the main branch.
- Measure test coverage, but do not chase a coverage number. Why: meaningful tests matter more than a percentage.
- Add visual regression tests (screenshot comparison) for important UI. Why: unintended visual changes are caught before release.
- Run an automated smoke test after every deploy. Why: a broken deploy is caught in minutes, not by users.
- Build test data with builders or factories that have sensible defaults. Why: tests stay short and show only the values that matter.
- Use real photos and real data in tests, and clearly mark test records as tests while keeping them separate from real records. Why: realistic inputs catch real failures and test data never mixes with live data.
- Add contract tests between services that talk to each other. Why: an API change that breaks a consumer is caught before deploy.
- Keep the test suite fast and able to run in parallel. Why: slow suites get skipped.
