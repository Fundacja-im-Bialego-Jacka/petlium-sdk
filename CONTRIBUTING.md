# Contributing

Start a branch from main and open a pull request. Run `./tests/run.sh python` or substitute the language you changed. Use `./tests/run.sh` to check all seven. The tests use a dummy key. Keep credentials and real partner data out of fixtures and logs.

For API changes, export `GET /openapi.json` from the matching Petlium server into `openapi/petlium.json`. Check the diff, update the affected methods and models, then extend the shared cases in `tests/check.py` and all seven probes. CI compares the tested paths to OpenAPI. Review schema and parameter changes separately.

Document visible changes in the changelog. Keep unrelated language versions unchanged. Check the registry-specific instructions before tagging a release.
