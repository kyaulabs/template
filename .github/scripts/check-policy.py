"""Check repository metadata from the root of a checkout."""

import json
import os
import re
import subprocess
import tomllib
from pathlib import Path

import yaml


for hook in ("pre-commit", "commit-msg"):
    path = f".github/hooks/{hook}"
    entry = subprocess.check_output(["git", "ls-files", "--stage", "--", path])
    if not entry.startswith(b"100755 "):
        raise SystemExit(f"{path} must be tracked and executable")

configs = {
    Path("cliff.toml"): tomllib.loads,
    Path(".markdownlint.json"): json.loads,
    **{path: yaml.safe_load for path in Path(".github").rglob("*.y*ml")},
}
for path, parse in configs.items():
    if path.is_symlink() or not path.is_file():
        raise SystemExit(f"Expected a regular file: {path}")
    try:
        parse(path.read_text(encoding="utf-8"))
    except (ValueError, yaml.YAMLError):
        raise SystemExit(f"Invalid configuration: {path}") from None

# Match the project name, not related repositories such as template-workflows.
repository = os.environ.get("GITHUB_REPOSITORY", "").lower()
if repository and repository != "kyaulabs/template":
    stale = re.compile(r"\bkyaulabs/template(?:\.git)?(?![\w.-])", re.IGNORECASE)
    for path in (Path("README.md"), Path("cliff.toml"), *Path(".github/workflows").glob("*.y*ml")):
        if path.is_file() and not path.is_symlink() and stale.search(path.read_text(encoding="utf-8")):
            raise SystemExit(f"{path}: replace references to the template with {repository}")
