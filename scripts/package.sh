#!/bin/bash
set -euo pipefail
mkdir -p artifacts
case "$1" in
  typescript|go|rust|python|php|ruby|java) ;;
  *) exit 1 ;;
esac
cp LICENSE "$1/LICENSE"
case "$1" in
  typescript) (cd typescript && npm pack --pack-destination ../artifacts) ;;
  go) tar -czf artifacts/petlium-go.tar.gz go ;;
  rust)
    (cd rust && cargo package --locked --allow-dirty --no-verify)
    cp rust/target/package/*.crate artifacts/ ;;
  python)
    python3 -m venv "$RUNNER_TEMP/build"
    "$RUNNER_TEMP/build/bin/pip" install build
    "$RUNNER_TEMP/build/bin/python" -m build --outdir "$PWD/artifacts" python ;;
  php)
    (cd php && composer validate && zip -rq ../artifacts/petlium-php.zip src composer.json README.md LICENSE) ;;
  ruby) (cd ruby && gem build petlium.gemspec && mv *.gem ../artifacts/) ;;
  java) cp java/target/petlium-*.jar artifacts/ ;;
esac
