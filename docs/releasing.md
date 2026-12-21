# Releasing

Work branches merge into `develop`. Promote a reviewed `release/X.Y.Z` branch
to `main`, publish from that merge and back-merge `main` into `develop`.
The repository policy workflow validates changes; it does not publish releases.

## Choose the version

Inspect the commits and behavior since the last published `vX.Y.Z` tag. Follow
[Semantic Versioning](https://semver.org/): use the highest applicable change.

* **Major:** incompatible public changes (`!` or `BREAKING CHANGE:`).
* **Minor:** backwards-compatible functionality (`feat`).
* **Patch:** backwards-compatible fixes, including `fix` and `patch`.

Assess reverts and performance changes by their effect. Documentation and
maintenance alone need not trigger a release. For a first release or a project
still in `0.x`, agree on the compatibility policy before choosing the version.
Use `git cliff --bumped-version` as a suggestion, not a publishing command.

## Prepare

Start with a clean checkout and a reviewed `origin/develop`. Confirm there is
no existing release branch, tag or GitHub release for the proposed version.
Use the actual version in place of `0.1.0`:

```sh
version=0.1.0
git fetch origin --tags
git switch -c "release/$version" origin/develop
git cliff --tag "v$version" --output CHANGELOG.md
```

`--tag` labels the upcoming entry without creating a Git tag. Without `--tag`,
`git cliff --output CHANGELOG.md` groups pending changes under `[unreleased]`.
Use `--github-repo OWNER/REPOSITORY` if the upstream cannot be detected.
Check links, previous releases, breaking changes and migration instructions.
Update project version files and stage them explicitly with the changelog.

```sh
git add CHANGELOG.md
git diff --cached
git commit -S -s -m "chore(release): prepare v$version" \
  -m "Record the reviewed changes and version for the release from develop."
git push -u origin HEAD
```

## Review and publish

1. `kyaulabs-bot` opens a [templated PR](../.github/PULL_REQUEST_TEMPLATE.md)
   from the release branch to `main`. Include the compatibility decision and
   validation evidence. Run all Test Plan items against the latest head.
2. Wait for required checks. After `kyau` approves, the bot merges the exact
   reviewed head with a merge commit. Do not squash, retag or publish the
   unmerged branch.
3. Verify the merged PR's commit SHA and the checks for that exact `main`
   commit. If a project has release automation, monitor it instead of creating
   a second tag or release.
4. For a manual release, copy the [release template](../.github/RELEASE_TEMPLATE.md)
   into a local notes file. Replace every placeholder. Include the new changelog
   section, upgrade notes and actual verification results. Check intended assets
   and checksums; do not attach credentials or private build outputs.

Use the merged PR number and the reviewed notes file below. Verify the PR is
merged into `main` and the resulting commit is the one you tested before tagging.

```sh
pr=123
sha=$(gh pr view "$pr" --json mergeCommit --jq '.mergeCommit.oid')
git fetch origin main
git show --no-patch "$sha"
git tag -s "v$version" "$sha" -m "Release v$version"
git push origin "refs/tags/v$version"
gh release create "v$version" --verify-tag --title "v$version" --notes-file release-notes.md
```

Verify the published tag, notes, download links and any checksums. If publication
fails after tagging, verify the existing tag and retry only the missing step.
Never move an existing published tag.

## Back-merge

Have `kyaulabs-bot` open a PR from `main` to `develop`. Run the checks and Test
Plan again, obtain `kyau`'s approval and merge with a merge commit. Verify
`git merge-base --is-ancestor "$sha" origin/develop` after fetching. Check that
referenced issues closed on the default branch. Retain `release/X.Y.Z`.
