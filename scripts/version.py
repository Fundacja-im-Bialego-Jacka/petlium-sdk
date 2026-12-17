"""Validate SDK tags before a release. Run at the repository root."""

import json
import re
import sys
import tomllib
import xml.etree.ElementTree as ET
from pathlib import Path


def check(tag):
    match = re.fullmatch(r"(typescript|go|rust|python|php|ruby|java)/v((?:0|[1-9][0-9]*)(?:\.(?:0|[1-9][0-9]*)){2})", tag)
    if not match:
        raise SystemExit("Expected <sdk>/v<major>.<minor>.<patch>")
    sdk, version = match.groups()
    if sdk == "go" and int(version.split(".")[0]) >= 2:
        raise SystemExit("Go major versions 2+ require a new module path")
    # Composer and Go derive the version from the tag.
    versions = {
        "typescript": json.loads(Path("typescript/package.json").read_text())["version"],
        "python": tomllib.loads(Path("python/pyproject.toml").read_text())["project"]["version"],
        "rust": tomllib.loads(Path("rust/Cargo.toml").read_text())["package"]["version"],
        "ruby": re.search(r's.version = "([^"]+)"', Path("ruby/petlium.gemspec").read_text())[1],
        "java": ET.parse("java/pom.xml").findtext("{*}version"),
    }
    if versions.get(sdk, version) != version:
        raise SystemExit(f"{tag} does not match package version {versions[sdk]}")
    return sdk


if __name__ == "__main__":
    print(check(sys.argv[1]))
