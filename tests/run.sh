#!/bin/sh
set -eu
cd "$(dirname "$0")/.."
if [ "$#" -eq 0 ]; then
  set -- typescript go rust python php ruby java
fi
for sdk in "$@"; do
  case "$sdk" in
    typescript)
      (cd typescript && npm ci && npm run build)
      python3 tests/check.py node tests/check.mjs ;;
    go)
      (cd go && go vet ./... && python3 ../tests/check.py go run ../tests/check.go) ;;
    rust)
      (cd rust && cargo build --locked && python3 ../tests/check.py cargo test --locked --test contract -- --ignored) ;;
    python) PYTHONPATH=python python3 tests/check.py python3 tests/probe.py ;;
    php) python3 tests/check.py php tests/check.php ;;
    ruby) python3 tests/check.py ruby tests/check.rb ;;
    java)
      mvn -q -f java/pom.xml package dependency:copy-dependencies
      python3 tests/check.py java -cp 'java/target/classes:java/target/dependency/*' tests/Check.java ;;
    *) echo "Unknown SDK" >&2; exit 1 ;;
  esac
done
