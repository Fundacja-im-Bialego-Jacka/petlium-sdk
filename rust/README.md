# Petlium for Rust

Run `cargo add petlium@=0.1.0` in your application. This client uses blocking I/O.

```rust
fn main() -> Result<(), petlium::Error> {
    let client = petlium::Client::from_env()?;
    let page = client.list_species(&[("q", "dog"), ("lang", "pl"), ("limit", "5")])?;
    for species in page.data {
        println!("{} {:?}", species.id, species.name);
    }
    Ok(())
}
```

The SDK connects to `https://api.petlium.dev` by default. No API key is required. Optionally set `PETLIUM_API_KEY` on your server to track usage under your partner account. Only override `PETLIUM_API_URL` with a trusted origin.
