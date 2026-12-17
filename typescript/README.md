# Petlium for TypeScript

Use Node.js 20+ on the server. In this directory run `npm ci && npm run build`. From your ESM app run `npm install /path/to/petlium-sdk/typescript`.

```ts
import { Petlium } from "petlium";

const client = new Petlium();
const page = await client.listSpecies({ q: "dog", lang: "pl", limit: 5 });
for (const species of page.data) {
  if (species.has_breeds) {
    const breeds = await client.listBreeds(species.id, { lang: "pl" });
    console.log(species.name, breeds.data);
  }
}
```

The SDK connects to `https://api.petlium.dev` by default. No API key is required. Optionally set `PETLIUM_API_KEY` on your server to track usage under your partner account. Only override `PETLIUM_API_URL` with a trusted origin.
