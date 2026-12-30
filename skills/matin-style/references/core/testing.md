# Testing

- When fixing a bug, add a regression test that fails without the fix and passes with it. Why: proves the fix and stops the bug from coming back.
- After implementing a feature, always test it end to end with Playwright at desktop, tablet, and mobile viewport sizes. Why: features often break only at one screen size.
