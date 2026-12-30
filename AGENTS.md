# Working in this repository

- Read [CONTRIBUTING.md](CONTRIBUTING.md) and the affected code before editing.
  Preserve unrelated work. Ask before changing scope, permissions or dependencies.
- Start from current `origin/develop` on `<type>/<user>-<six-hex-id>-<description>`.
  Never push directly to `main` or `develop`.
- For behavior changes, reproduce the problem with a focused test, make it pass,
  then refactor. Run the relevant checks and review the diff before handoff.
- Do not read or commit credentials. Use examples with placeholders. Keep the
  staged Betterleaks and commit-message hooks enabled; never bypass a failed check.
- Sign Conventional Commits with GPG. Explain what changed and why. Stage only
  intended files and report the tests run, failures and outstanding risks.
- Use the [PR template](.github/PULL_REQUEST_TEMPLATE.md). Complete the Test Plan
  against the current head before approval. Follow [the release procedure](docs/releasing.md)
  only for authorized releases.
