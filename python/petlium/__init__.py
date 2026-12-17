"""Synchronous server-side client for the Petlium API."""

import json
import os
import re
from http.client import HTTPConnection, HTTPSConnection
from typing import Any, Generic, TypedDict, TypeVar
from urllib.parse import urlencode, urlsplit

from .models import BloodGroupPage, Breed, ColorPage, Profile, Species, Taxon

T = TypeVar("T")


class Page(TypedDict, Generic[T]):
    data: list[T]
    next_cursor: str | None


class PetliumError(Exception):
    def __init__(self, status: int, retry_after: str | None):
        super().__init__(f"Petlium HTTP {status}")
        self.status = status
        self.retry_after = retry_after


def _segment(value: str) -> str:
    if not re.fullmatch("[a-z][a-z0-9]{23}", value):
        raise ValueError("Invalid Petlium ID")
    return value


class Client:
    def __init__(self, key: str | None = None, base_url: str | None = None):
        key = os.getenv("PETLIUM_API_KEY", "") if key is None else key
        if key and not re.fullmatch("[!-~]+", key):
            raise ValueError("Invalid Petlium key")
        url = urlsplit(base_url or os.getenv("PETLIUM_API_URL") or "https://api.petlium.dev")
        if not url.hostname or not (url.scheme == "https" or (
            url.scheme == "http" and url.hostname in ("localhost", "127.0.0.1")
        )):
            raise ValueError("Use HTTPS or local development HTTP")
        self._url = url
        self._key = key

    def _get(self, path: str, filters: dict) -> Any:
        query = urlencode({
            k: str(v).lower() if isinstance(v, bool) else v
            for k, v in filters.items() if v is not None
        })
        transport = HTTPSConnection if self._url.scheme == "https" else HTTPConnection
        conn = transport(self._url.hostname, self._url.port, timeout=10)
        try:
            target = "/v1/" + path + ("?" + query if query else "")
            headers = {"Authorization": "Bearer " + self._key} if self._key else {}
            conn.request("GET", target, headers=headers)
            response = conn.getresponse()
            if response.status != 200:
                raise PetliumError(response.status, response.getheader("Retry-After"))
            return json.load(response)
        finally:
            conn.close()

    def list_species(self, **filters) -> Page[Species]:
        return self._get("species", filters)

    def get_species(self, species_id: str, *, lang: str | None = None) -> Species:
        return self._get("species/" + _segment(species_id), {"lang": lang})

    def list_breeds(self, species_id: str, **filters) -> Page[Breed]:
        return self._get(f"species/{_segment(species_id)}/breeds", filters)

    def get_breed(self, breed_id: str, *, lang: str | None = None) -> Breed:
        return self._get("breeds/" + _segment(breed_id), {"lang": lang})

    def list_taxa(self, **filters) -> Page[Taxon]:
        return self._get("taxa", filters)

    def get_taxon(self, taxon_id: str, *, lang: str | None = None) -> Taxon:
        return self._get("taxa/" + _segment(taxon_id), {"lang": lang})

    def list_animal_colors(self, **filters) -> ColorPage:
        return self._get("animal-colors", filters)

    def list_animal_measurements(self, **filters) -> Page[Profile]:
        return self._get("animal-measurements", filters)

    def list_animal_sizes(self, **filters) -> Page[Profile]:
        return self._get("animal-sizes", filters)

    def list_life_expectancy(self, **filters) -> Page[Profile]:
        return self._get("life-expectancy", filters)

    def list_life_stages(self, **filters) -> Page[Profile]:
        return self._get("life-stages", filters)

    def list_coat_types(self, **filters) -> Page[Profile]:
        return self._get("coat-types", filters)

    def list_eye_colors(self, **filters) -> Page[Profile]:
        return self._get("eye-colors", filters)

    def list_distinctive_features(self, **filters) -> Page[Profile]:
        return self._get("distinctive-features", filters)

    def list_blood_groups(self, species_id: str, **filters) -> BloodGroupPage:
        return self._get(f"species/{_segment(species_id)}/blood-groups", filters)
