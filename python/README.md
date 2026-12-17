# Petlium for Python

Install in a Python 3.11+ virtual environment with `python -m pip install /path/to/petlium-sdk/python`.

```python
from petlium import Client

client = Client()
page = client.list_species(q="dog", lang="pl", limit=5)
for species in page["data"]:
    if species["has_breeds"]:
        breeds = client.list_breeds(species["id"], lang="pl")
        print(species["name"], breeds["data"])
```

The SDK connects to `https://api.petlium.dev` by default. No API key is required. Optionally set `PETLIUM_API_KEY` on your server to track usage under your partner account. Only override `PETLIUM_API_URL` with a trusted origin.
