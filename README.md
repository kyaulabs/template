# 📘 template

[https://kyaulabs.com/](https://kyaulabs.com/)

[![Contributor Covenant](https://img.shields.io/badge/contributor%20covenant-2.1-4baaaa.svg?logo=open-source-initiative&logoColor=4baaaa)](CODE_OF_CONDUCT.md) &nbsp; [![Conventional Commits](https://img.shields.io/badge/conventional%20commits-1.0.0-fe5196?style=flat&logo=conventionalcommits)](https://www.conventionalcommits.org/en/v1.0.0/) &nbsp; [![GitHub](https://img.shields.io/github/license/kyaulabs/template?logo=creativecommons)](LICENSE) &nbsp; [![Betterleaks](https://img.shields.io/badge/protected%20by-betterleaks-blue?logo=git&logoColor=seagreen&color=seagreen)](https://github.com/betterleaks/betterleaks)\
[![Semantic Versioning](https://img.shields.io/github/v/release/kyaulabs/template?include_prereleases&logo=semver&sort=semver)](https://semver.org) &nbsp; [![Discord](https://img.shields.io/discord/88713030895943680?logo=discord&color=blue&logoColor=white)](https://discord.gg/DSvUNYm)

## About

Start a KYAU Labs repository with signed commits, staged secret scanning,
contribution guidelines and a GitHub Actions policy check. Add the build, tests
and packaging for your own stack.

* [Quick Start](#quick-start)
* [Included Files](#included-files)
* [Prerequisites](#prerequisites)
* [Customization Checklist](#customization-checklist)
* [Documentation](#documentation)
* [Attribution](#attribution)

## Quick Start

Choose **Use this template → Create a new repository** or run the following
with an authenticated GitHub CLI. Replace `my-project` and choose the intended
visibility before running it.

```sh
name=my-project
gh repo create "kyaulabs/$name" --template kyaulabs/template --private --clone
cd "$name"
```

Follow [repository setup](docs/setup.md) to create `develop` from the same
history as `main`. Review the hooks before enabling them in each clone:

```sh
chmod u+x .github/hooks/*
git config --local core.hooksPath .github/hooks
```

## Included Files

* `.editorconfig`, `.gitattributes` and `.gitignore` set portable editor and Git defaults.
* `.github/hooks/`, `commitlint.config.cjs` and `cliff.toml` handle local checks and changelogs.
* `.github/` includes ownership, funding, issue, PR and release templates,
  repository policy CI and Dependabot updates for Actions.
* `AGENTS.md`, `CONTRIBUTING.md`, `SECURITY.md` and `CODE_OF_CONDUCT.md`
  describe how to work on the project and report concerns.

## Prerequisites

Use Git with GPG signing, Bash, [Betterleaks](https://github.com/betterleaks/betterleaks),
Node.js and Commitlint. Maintainers also use GitHub CLI and git-cliff.
See [tool installation](docs/setup.md#tools) for versions and commands.

## Customization Checklist

* [ ] Replace the template title, description, badges, example commands and links.
* [ ] Confirm the [license](LICENSE), owners, funding and private reporting contacts.
* [ ] Tailor the ignore rules, contributor instructions and agent guidance.
* [ ] Add project tests, build commands and any required CI jobs.
* [ ] Verify the hooks, `main` and `develop`, bot permissions and required checks.
* [ ] Review release instructions before publishing anything.

## Documentation

* [Repository setup and GitHub settings](docs/setup.md)
* [Issues, commits and pull requests](CONTRIBUTING.md)
* [Releases and back-merges](docs/releasing.md)
* [Security policy](SECURITY.md) and [Code of Conduct](CODE_OF_CONDUCT.md)

## Attribution

* [Commitlint](https://github.com/conventional-changelog/commitlint)
* [git-cliff](https://github.com/orhun/git-cliff)
* [Betterleaks](https://github.com/betterleaks/betterleaks)
