# Contributing

Use GitHub Issues for bugs and feature requests, and [Discord](https://discord.gg/DSvUNYm)
for general support. Report vulnerabilities privately using [SECURITY.md](SECURITY.md).
Do not post credentials or private logs.

## Issues

Search existing issues before opening a new one. Describe the impact, affected
component and acceptance criteria. For bugs, include the version, reproduction
steps and expected versus actual behavior.

Choose the most specific GitHub **issue type** available. KYAU Labs uses Bug,
Feature, Patch, Documentation, Performance, Refactor, Style, Test, CI/CD, Chore
and Security. These are organization issue types, not labels. Use project fields
for priority and status where available. Labels such as `help wanted` and
`good first issue` add context. Use Security only for work safe to discuss publicly.

## Git Flow

<div align="center" style="background:#0d1117"><img src=".github/media/git-flow.svg" width="240" height="365" alt="Git Flow branch diagram" style="margin-bottom:2ch" /></div>

Start from current `develop`. Fork first if you lack write access. In a fork,
fetch from the upstream repository instead of your fork's `origin`.

```sh
git fetch origin
git switch -c "fix/$(gh api user --jq .login)-$(openssl rand -hex 3)-empty-input" origin/develop
```

Use `<type>/<github-user>-<six-hex-id>-<description>`. Replace `fix` and
`empty-input` with the relevant type and a short hyphenated description.
[Install and enable the hooks](docs/setup.md#tools) before committing.
Never push changes directly to `develop` or `main`.

## Conventional Commits

Write `type(scope): subject` with an optional scope. Use a short imperative
subject without a trailing period. Keep the header and body lines within 100
characters. Separate the explanation and trailers with blank lines.

* `feat` introduces functionality. `fix`, `patch` and `perf` describe compatible fixes or improvements.
* `build`, `ci`, `docs`, `refactor`, `revert`, `style`, `test` and `chore` describe other changes.
* `ignore` and `chore(release)` omit routine entries from the changelog.
  Mark breaking changes with `!` or a `BREAKING CHANGE:` footer and explain the migration.

Stage only intended files and review `git diff --cached`. Betterleaks scans staged
additions; Commitlint validates the message. Fix failures rather than bypassing the hooks.
Use `git commit -S -s` for a GPG signature and sign-off. They are separate checks.

```text
fix(parser): reject empty input

Return a validation error before opening the output file. This preserves
existing data when the input is empty.

Fixes #42
Signed-off-by: Alex Example <alex@example.org>
```

Use `Refs: #42` for partial work. A closing reference takes effect when the
commit reaches the default branch. For assisted work, record the model in an
`Implemented-by:` trailer before the human sign-off.

## Pull requests

1. Add a regression test for behavior changes, update affected documentation
   and run the project's tests and [repository checks](docs/setup.md#repository-policy).
2. Push the work branch with `git push -u origin HEAD`. Target `develop` and
   use the [PR template](.github/PULL_REQUEST_TEMPLATE.md).
3. For maintainer work, `kyau` signs the commits and `kyaulabs-bot` opens the PR.
   Record actual results for every Test Plan item on the current head. Refresh
   affected results after changes.
4. Wait for CI, then obtain `kyau`'s review (`✔️ Approved by: @kyau`). The bot
   merges the reviewed head. Follow [the release procedure](docs/releasing.md)
   to promote changes to `main`.

Contributions are covered by the project's [license](LICENSE). Contact a
maintainer before submitting work if you have licensing concerns.
