import type { Species, Breed, Taxon, Profile, ColorPage, BloodGroupPage } from "./models.js";
export * from "./models.js";

export interface Page<T> {
  data: T[];
  next_cursor: string | null;
}

type Paging = { cursor?: string; limit?: number };
type Locale = { lang?: string };
export type ProfileFilters = Paging & Locale & {
  species_id?: string;
  breed_id?: string;
  scope?: "species" | "breed";
};
type Search = Paging & Locale & { q?: string };
type Filters = Record<string, string | number | boolean | undefined>;

export class PetliumError extends Error {
  constructor(readonly status: number, readonly retryAfter: string | null) {
    super(`Petlium HTTP ${status}`);
  }
}

function segment(id: string) {
  if (!/^[a-z][a-z0-9]{23}$/.test(id)) throw new TypeError("Invalid Petlium ID");
  return id;
}

export class Petlium {
  #key: string;
  #base: string;

  constructor(key = process.env.PETLIUM_API_KEY ?? "", base = process.env.PETLIUM_API_URL || "https://api.petlium.dev") {
    if (key && !/^[!-~]+$/.test(key)) throw new TypeError("Invalid Petlium key");
    const url = new URL(base);
    if (url.protocol !== "https:" && !(url.protocol === "http:" && ["localhost", "127.0.0.1"].includes(url.hostname)))
      throw new TypeError("Use HTTPS or local development HTTP");
    this.#key = key;
    this.#base = url.origin;
  }

  async #get<T>(path: string, filters: Filters): Promise<T> {
    const url = new URL("/v1/" + path, this.#base);
    for (const [k, v] of Object.entries(filters)) {
      if (v !== undefined) url.searchParams.set(k, String(v));
    }
    const response = await fetch(url, {
      headers: this.#key ? { Authorization: "Bearer " + this.#key } : {},
      signal: AbortSignal.timeout(10000),
      redirect: "manual",
    });
    if (response.status !== 200) {
      await response.body?.cancel();
      throw new PetliumError(response.status, response.headers.get("retry-after"));
    }
    return await response.json() as T;
  }

  listSpecies(filters: Search & { has_breeds?: boolean } = {}) {
    return this.#get<Page<Species>>("species", filters);
  }
  getSpecies(id: string, filters: Locale = {}) {
    return this.#get<Species>("species/" + segment(id), filters);
  }
  listBreeds(speciesId: string, filters: Search & { kind?: string } = {}) {
    return this.#get<Page<Breed>>(`species/${segment(speciesId)}/breeds`, filters);
  }
  getBreed(id: string, filters: Locale = {}) {
    return this.#get<Breed>("breeds/" + segment(id), filters);
  }
  listTaxa(filters: Search & { rank?: string } = {}) {
    return this.#get<Page<Taxon>>("taxa", filters);
  }
  getTaxon(id: string, filters: Locale = {}) {
    return this.#get<Taxon>("taxa/" + segment(id), filters);
  }
  listAnimalColors(filters: Paging & Locale & {
    species_id?: string; breed_id?: string; strict?: boolean;
    category?: "coat" | "plumage" | "scales" | "pattern" | "morph";
  } = {}) {
    return this.#get<ColorPage>("animal-colors", filters);
  }

  listAnimalMeasurements(filters: ProfileFilters = {}) {
    return this.#get<Page<Profile>>("animal-measurements", filters);
  }

  listAnimalSizes(filters: ProfileFilters = {}) {
    return this.#get<Page<Profile>>("animal-sizes", filters);
  }

  listLifeExpectancy(filters: ProfileFilters = {}) {
    return this.#get<Page<Profile>>("life-expectancy", filters);
  }

  listLifeStages(filters: ProfileFilters = {}) {
    return this.#get<Page<Profile>>("life-stages", filters);
  }

  listCoatTypes(filters: ProfileFilters = {}) {
    return this.#get<Page<Profile>>("coat-types", filters);
  }

  listEyeColors(filters: ProfileFilters = {}) {
    return this.#get<Page<Profile>>("eye-colors", filters);
  }

  listDistinctiveFeatures(filters: ProfileFilters = {}) {
    return this.#get<Page<Profile>>("distinctive-features", filters);
  }

  listBloodGroups(speciesId: string, filters: Paging & {
    group_id?: string; classification?: string; kind?: string;
  } = {}) {
    return this.#get<BloodGroupPage>(`species/${segment(speciesId)}/blood-groups`, filters);
  }
}
