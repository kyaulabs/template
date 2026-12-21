# Repository setup

## Create the repository

Use the [Quick Start](../README.md#quick-start). Copy the default branch only:
GitHub creates independent histories when generating all template branches.
You do not need to remove `.git`, initialize a new history or make an empty commit.

Check `gh repo view --json defaultBranchRef` and `git branch -a`. For a new
repository, make `main` the default and create `develop` from the same commit.
If GitHub used another default name, rename it to `main` in GitHub first, then
fetch the new name. If both branches already exist, do not recreate them.

```sh
git fetch origin
gh api --method POST 'repos/{owner}/{repo}/git/refs' \
  -f ref=refs/heads/develop -f sha="$(git rev-parse origin/main)"
git fetch origin
git switch --track origin/develop
```

Make customizations on a [work branch](../CONTRIBUTING.md#git-flow). Replace
the README, including its badge targets and clone command. Confirm the existing
AGPL license is appropriate before accepting contributions. Keep the chosen
license in `LICENSE` so local links resolve. Add stack-specific ignores using
[GitHub's examples](https://github.com/github/gitignore) as needed.

## Tools

Configure [GitHub-verified GPG signing](https://docs.github.com/en/authentication/managing-commit-signature-verification)
for the author account. Install Git, GitHub CLI, Node.js 24 with npm,
[Gitleaks](https://github.com/gitleaks/gitleaks#installing) 8.19 or newer and
[git-cliff](https://git-cliff.org/docs/installation/) 2.14 or newer.
If your project does not already provide Commitlint:

```sh
npm install -g @commitlint/cli@21.2.2 @commitlint/config-conventional@21.2.2
```

Keep `commitlint.config.cjs`. Inspect `.github/hooks/` and check
`git config --get core.hooksPath` before changing the setting. Reconcile any
existing hooks; setting this path replaces Git's previous lookup location.
In each trusted clone, run:

```sh
chmod u+x .github/hooks/*
git config --local core.hooksPath .github/hooks
printf 'build: verify toolchain\n' | commitlint
gitleaks git --pre-commit --staged --redact --no-banner .
```

## GitHub settings

Repository files do not configure collaborators, rulesets or webhooks.
Check inherited organization settings before adding repository overrides.

1. Under **Settings → General**, review visibility, enabled features, sponsorships
   and the social preview (1280 × 640). Update `.github/FUNDING.yml`,
   `.github/CODEOWNERS`, support links and security contacts. Code owners need
   write access. Enable private vulnerability reporting where available.
2. Under **Collaborators and teams**, grant `kyaulabs-bot` **Write** only for
   projects using the KYAU Labs bot workflow. Verify the bot can open PRs and
   merge approved heads. Do not grant administrator access for routine merges.
3. Under **Actions**, allow the pinned actions used by the project. The policy
   workflow needs only read access to repository contents. Review the plan's
   [Actions billing and storage allowances](https://docs.github.com/en/billing/concepts/product-billing/github-actions)
   and artifact retention before adding builds. Cache limits are per repository;
   included storage and overage charges depend on the plan and settings.
4. Run the policy workflow on a PR before requiring its check. Configure active
   branch rulesets under **Settings → Rules**. Check that the repository plan
   supports enforcement, especially for private repositories.

| Branch | Requirements |
| --- | --- |
| `main` (default) | Signed commits, PR, one approval, `Repository policy`, merge commits only |
| `develop` | Signed commits, PR, one approval, `Repository policy`, merge or rebase |
| `release/**/*` | Signed commits and restricted creation |
| Other branches with a slash | Signed commits; exclude release branches |

Block deletion and force pushes in all four rulesets. Restrict work and release
branch exceptions to the designated maintainer and bot. Do not grant bypasses
on `main` or `develop`. Keep release branches; remove merged work branches.

## Repository policy

[Repository policy](../.github/workflows/repository-policy.yml) checks commits,
secret exposure, shell scripts, hook modes, Markdown, configuration files and
stale project links. In a derived repository, replace template badge URLs,
repository links and clone instructions before requesting review. Run these
checks locally with the corresponding tools installed:

```sh
git fetch origin
commitlint --from origin/develop --to HEAD
gitleaks git --redact --no-banner .
shellcheck .github/hooks/*
GITHUB_REPOSITORY=$(gh repo view --json nameWithOwner -q .nameWithOwner) \
  python3 .github/scripts/check-policy.py
markdownlint-cli2 --no-modules '*.md' 'docs/**/*.md' '.github/**/*.md'
```

The metadata check needs Python 3.11+ and PyYAML. Install ShellCheck,
actionlint and markdownlint-cli2 for linting. Run `actionlint` at the project
root to check all workflows. Use the workflow's pinned versions for parity.
Dependabot checks GitHub Actions weekly; review updates before merging.
Add application-specific builds and tests separately.

Review each [workflow example](https://github.com/kyaulabs/template-workflows)
before copying it. Some run on pushes or completed workflows, not just manual
requests. Check triggers, action versions, runner trust, permissions and secrets.
See [Unity activation](https://github.com/kyaulabs/template-workflows/blob/develop/docs/unity-activation.md)
for Unity projects.

## Optional Discord notifications

Create a webhook in the destination channel under **Integrations**. In the
repository's **Settings → Webhooks**, add the Discord webhook URL with `/github`
appended, select `application/json` and subscribe only to needed events such as
pull requests and releases. Treat the URL as a secret. Check recent deliveries
and the destination channel; rotate the webhook if its URL is exposed.
