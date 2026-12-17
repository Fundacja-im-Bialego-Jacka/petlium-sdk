from typing import NotRequired, TypedDict

class ExternalRef(TypedDict):
    system: str
    value: str
    url: str | None


class ParentRef(TypedDict):
    id: str
    scientific_name: str
    rank: str


class SpeciesTaxon(TypedDict):
    id: str
    scientific_name: str
    rank: str
    is_primary: bool


class Species(TypedDict):
    id: str
    status: str
    merged_into: str | None
    replaced_by: list[str]
    name: str | None
    names: dict[str, str]
    has_breeds: bool
    taxa: list[SpeciesTaxon]
    external_refs: list[ExternalRef]


class Breed(TypedDict):
    id: str
    species_id: str
    kind: str
    status: str
    merged_into: str | None
    replaced_by: list[str]
    name: str | None
    names: dict[str, str]
    external_refs: list[ExternalRef]


class Taxon(TypedDict):
    id: str
    scientific_name: str
    authorship: str | None
    rank: str
    status: str
    merged_into: str | None
    replaced_by: list[str]
    name: str
    names: dict[str, str]
    synonyms: list[str]
    parent: ParentRef | None
    external_refs: list[ExternalRef]


class BloodGroup(TypedDict):
    id: str
    name: str
    kind: str
    parent_id: str | None
    classification: str
    evidence: str
    source_url: str
    verified_on: str
    results: list[str]


class BloodGroupPage(TypedDict):
    species_id: str
    covered: bool
    coverage: str
    evidence_status: str
    completeness: str
    source_url: str | None
    additional_source_urls: list[str]
    verified_on: str | None
    note: str | None
    data: list[BloodGroup]
    next_cursor: str | None


class ColorSource(TypedDict):
    system: str
    kind: str
    url: str


class AnimalColor(TypedDict):
    id: str
    name: str
    names: dict[str, str]
    category: str
    sources: list[ColorSource]


class ColorPage(TypedDict):
    species_id: str | None
    breed_id: str | None
    fallback: bool
    data: list[AnimalColor]
    next_cursor: str | None


class Profile(TypedDict):
    sources: list[str]
    species_id: str
    breed_id: NotRequired[str | None]
    ci95_high: NotRequired[float | None]
    ci95_low: NotRequired[float | None]
    code: NotRequired[str | None]
    max_kg_exclusive: NotRequired[float | None]
    max_months_exclusive: NotRequired[int | None]
    mean_cm: NotRequired[float | None]
    mean_kg: NotRequired[float | None]
    median_kg: NotRequired[float | None]
    min_age_months: NotRequired[int | None]
    min_kg: NotRequired[float | None]
    min_months: NotRequired[int | None]
    name: NotRequired[str | None]
    names: NotRequired[dict[str, str] | None]
    observed_max_cm: NotRequired[float | None]
    observed_min_cm: NotRequired[float | None]
    p25_kg: NotRequired[float | None]
    p75_kg: NotRequired[float | None]
    population: NotRequired[str | None]
    sample_size: NotRequired[int | None]
    scheme: NotRequired[str | None]
    sd_cm: NotRequired[float | None]
    sd_kg: NotRequired[float | None]
    sex: NotRequired[str | None]
    years_at_birth: NotRequired[float | None]
