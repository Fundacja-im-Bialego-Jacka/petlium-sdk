# Releasing one SDK

## Build and test

Pull requests and pushes to main run seven test and build jobs. Download the archives from the Actions run. They contain SDK code and are accessible to repository readers.

1. Choose a language and a stable semantic version. Update its manifest and lockfile where applicable. Go and PHP use the Git tag directly. Go v2 requires a new module path.
2. Merge to main and check that all jobs pass. Check the tag locally with `python3 scripts/version.py typescript/v0.1.0`.
3. Run **Release SDK** manually on main with the proposed tag to rehearse the checks and checksum generation. Leave `publish_existing` unchecked for a dry run.
4. To release, tag a verified commit on main with `git tag -a typescript/v0.1.0 -m 'TypeScript 0.1.0'` and push that tag with `git push origin refs/tags/typescript/v0.1.0`. Use the matching directory name for each language. Protect release tags and limit tag creation to maintainers.

The tag workflow tests all seven clients, then creates a GitHub Release with the selected artifacts and SHA-256 checksums. Release artifacts are public. Never embed credentials in a release. Use new versions for subsequent releases.

## Registry publishing

Automatic tag publication requires a public repository and the repository variable `PUBLISH_PACKAGES=true`. Keep it false until accounts, namespaces and credentials are ready. Changing this variable does not replay earlier tags. Registry publication runs in a GitHub environment named after the language. Set required reviewers where available.

| Directory | Destination | One-time setup |
| --- | --- | --- |
| typescript | npm package `petlium` | Secure the package name and configure npm trusted publishing for owner `bialyjack`, repository `petlium-sdk`, workflow `release.yml`, environment `typescript`. Bootstrap the first version with an authorized npm account if required. |
| python | PyPI project `petlium` | Set a pending or existing trusted publisher for the same owner, repository and workflow, environment `python`. |
| rust | crates.io crate `petlium` | Set the environment secret `CARGO_REGISTRY_TOKEN` with publishing access. |
| ruby | RubyGems gem `petlium` | Configure a trusted publisher for the same repository and workflow, environment `ruby`, under RubyGems account `bialyjack` (258653). |
| java | Maven Central `dev.petlium:petlium` | Verify the namespace, publish the signing public key and set `CENTRAL_USERNAME`, `CENTRAL_PASSWORD`, `GPG_PRIVATE_KEY` and `GPG_PASSPHRASE` as environment secrets. Use Central token credentials. |
| php | Packagist `petlium/sdk` | Prepare a public GitHub mirror with composer.json at its root, register it on Packagist and enable its webhook. Set environment variable `PHP_MIRROR` to owner/repository and secret `PHP_MIRROR_TOKEN` to a token with contents write on that mirror only. The workflow pushes a standalone version tag containing just the tested PHP archive. |
| go | Go modules | The `go/vX.Y.Z` tag is the release. Go clients can discover the tag as soon as it is pushed. |

The Go tag itself is visible immediately when pushed. The external publication switch cannot hide Git tags on a public repository. npm, PyPI, RubyGems and PHP use the packaged artifacts. Cargo builds the crate from the tagged checkout and Maven rebuilds and signs the Java artifacts. If a registry upload fails, fix the configuration and rerun only failed jobs after checking the registry for an existing version.


## Publish an existing Python or Ruby release

For a tested GitHub release that predates registry setup, verify the release assets and their SHA256SUMS file against the original build. Set repository variables `PUBLISH_EXISTING_TAG` to the exact tag and `PUBLISH_EXISTING_SHA256` to the SHA-256 digest of the SHA256SUMS file. Run **Release SDK** on main with that tag and `publish_existing` checked. This publishes the existing files without rebuilding or changing the tag, independently of automatic tag publication. Remove both variables after the run. Confirm the uploaded checksums at the registry.
