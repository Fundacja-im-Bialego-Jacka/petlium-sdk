# Petlium SDKs

Choose a server-side client to search the reference catalog, display localized names and look up saved IDs. All seven SDKs use `https://api.petlium.dev` by default. Try the [species search examples](https://github.com/bialyjack/petlium-integration-cookbook/blob/main/recipes/sdks.md) without an API key.

## Install 0.1.0

Each [GitHub release](https://github.com/bialyjack/petlium-sdk/releases) includes SHA-256 checksums. Choose one SDK. These commands work without cloning this repository.

| SDK | Install in your project |
| --- | --- |
| [TypeScript](https://github.com/bialyjack/petlium-sdk/releases/tag/typescript/v0.1.0) | `npm install https://github.com/bialyjack/petlium-sdk/releases/download/typescript/v0.1.0/petlium-0.1.0.tgz` |
| [Go](https://github.com/bialyjack/petlium-sdk/releases/tag/go/v0.1.0) | `go get github.com/bialyjack/petlium-sdk/go@v0.1.0` |
| [Rust](https://github.com/bialyjack/petlium-sdk/releases/tag/rust/v0.1.0) | `cargo add petlium --git https://github.com/bialyjack/petlium-sdk.git --tag rust/v0.1.0` |
| [Python](https://github.com/bialyjack/petlium-sdk/releases/tag/python/v0.1.0) | `python -m pip install https://github.com/bialyjack/petlium-sdk/releases/download/python/v0.1.0/petlium-0.1.0-py3-none-any.whl` |
| [PHP](https://github.com/bialyjack/petlium-sdk/releases/tag/php/v0.1.0) | Run `composer config repositories.petlium vcs https://github.com/bialyjack/petlium-sdk-php` then `composer require petlium/sdk:0.1.0`. |
| [Ruby](https://github.com/bialyjack/petlium-sdk/releases/tag/ruby/v0.1.0) | Download the [gem](https://github.com/bialyjack/petlium-sdk/releases/download/ruby/v0.1.0/petlium-0.1.0.gem) and run `gem install --local petlium-0.1.0.gem`. |
| [Java](https://github.com/bialyjack/petlium-sdk/releases/tag/java/v0.1.0) | Add the [JAR](https://github.com/bialyjack/petlium-sdk/releases/download/java/v0.1.0/petlium-0.1.0.jar) and `com.google.code.gson:gson:2.13.2` to your classpath. |

## Build from source

Clone the repository, then select your language below for local installation instructions.

```sh
git clone https://github.com/bialyjack/petlium-sdk.git
cd petlium-sdk
```

| Client | Runtime | HTTP errors | Example with pagination |
| --- | --- | --- | --- |
| [TypeScript](typescript/) | Node.js 20+, ESM | `PetliumError` | [Node](tests/check.mjs) |
| [Go](go/) | Go 1.17+ | `*petlium.APIError` | [Go](tests/check.go) |
| [Rust](rust/) | Stable Rust, edition 2024 | `Error::Api` | [Rust](rust/tests/contract.rs) |
| [Python](python/) | Python 3.11+ | `PetliumError` | [Python](tests/probe.py) |
| [PHP](php/) | PHP 8.1+ with cURL | `Petlium\ApiException` | [PHP](tests/check.php) |
| [Ruby](ruby/) | Ruby 3.1+ | `Petlium::ApiError` | [Ruby](tests/check.rb) |
| [Java](java/) | JDK 17+, Maven | `Client.ApiException` | [Java](tests/Check.java) |

## Configuration

Anonymous requests share the Free plan limit per IP. To use your partner limit and track usage, set `PETLIUM_API_KEY` on the server. An absent or empty key omits the Authorization header. An invalid key is rejected without an anonymous retry.

Set `PETLIUM_API_URL` only to a trusted origin without a path. Anyone controlling this setting receives any configured key.

Clients use 10-second timeouts and do not follow redirects or schedule rate-limit retries. HTTP errors expose the status and the raw `Retry-After` header when present. On 429, wait for the indicated number of seconds before retrying. All keys for a partner share the limit.

## Operations

These methods cover the 15 GET operations in [Petlium's OpenAPI document](openapi/petlium.json). Python, Rust and Ruby use snake case. Go capitalizes the first letter. Pass the ID before any filters. Go takes a context first.

| Method | Required ID | Optional filters |
| --- | --- | --- |
| `listSpecies` | — | `q`, `lang`, `has_breeds`, `limit`, `cursor` |
| `getSpecies` | species | `lang` |
| `listBreeds` | species | `q`, `lang`, `kind`, `limit`, `cursor` |
| `getBreed` | breed | `lang` |
| `listTaxa` | — | `q`, `lang`, `rank`, `limit`, `cursor` |
| `getTaxon` | taxon | `lang` |
| `listAnimalMeasurements` | none | `species_id`, `breed_id`, `scope`, `lang`, `limit`, `cursor` |
| `listAnimalSizes` | none | `species_id`, `breed_id`, `scope`, `lang`, `limit`, `cursor` |
| `listLifeExpectancy` | none | `species_id`, `breed_id`, `scope`, `lang`, `limit`, `cursor` |
| `listLifeStages` | none | `species_id`, `breed_id`, `scope`, `lang`, `limit`, `cursor` |
| `listCoatTypes` | none | `species_id`, `breed_id`, `scope`, `lang`, `limit`, `cursor` |
| `listEyeColors` | none | `species_id`, `breed_id`, `scope`, `lang`, `limit`, `cursor` |
| `listDistinctiveFeatures` | none | `species_id`, `breed_id`, `scope`, `lang`, `limit`, `cursor` |
| `listAnimalColors` | none | `species_id`, `breed_id`, `category`, `strict`, `lang`, `limit`, `cursor` |
| `listBloodGroups` | species | `group_id`, `classification`, `kind`, `limit`, `cursor` |

Read records from `data`. Repeat the request with the same filters and `cursor` set to `next_cursor` until it is null. Save the ID and display `name`. Species and breed names can be null. Check `status`, `merged_into` and `replaced_by` when refreshing stored IDs.

For breed measurements, call `client.listAnimalMeasurements({ breed_id: breedId, limit: 5 })` in TypeScript or `client.list_animal_measurements(breed_id=breed_id, limit=5)` in Python. Each profile page contains `data` and `next_cursor`. Keep `sources` (registry keys), population and sex with each observation. Missing measurements are unknown. Only `species_id` and `sources` are required on every row.

A species filter includes its breeds. Use `scope=species` for definitions and `scope=breed` for breed rows. Life stages use the parent species even with a breed filter, so omit `scope=breed` for that lookup.

For animal colors, call `client.listAnimalColors({ breed_id: breedId, category: "coat", strict: true })` in TypeScript or `client.list_animal_colors(breed_id=breed_id, category="coat", strict=True)` in Python. Omit both IDs for the global vocabulary. Categories include `coat`, `plumage`, `scales`, `pattern` and `morph`. Without strict mode, check `fallback` before using a species palette for a breed. Keep each color’s `id`, `category` and `sources`. See the [Animal Colors recipe](https://github.com/bialyjack/petlium-integration-cookbook/blob/main/recipes/animal-colors.md).

For one blood group, use `group_id` and check the returned ID. Keep the catalog metadata, including `coverage`, `evidence_status`, `completeness` and `note`, even when `data` is empty.

## Verification

Run `./tests/run.sh` from the repository root with the runtimes above, npm, Cargo and Maven available. To check one language, run its lines from [the script](tests/run.sh) from the repository root. Each probe uses a temporary loopback HTTP server with a dummy key, an unset key and an empty key. The server checks authorization, paths, query encoding, pagination, empty catalogs, rate limiting and redirects. No database or live API is required.

## Releases

Each language has its own version and tag. See [release instructions](RELEASING.md), [contributing](CONTRIBUTING.md) and [changes](CHANGELOG.md). The TypeScript package name is `petlium`.

SDK code is available under the [MIT License](LICENSE). The API data has separate CC BY 4.0 terms.
