export interface ExternalRef {
  system: string;
  value: string;
  url: string | null;
}

export interface ParentRef {
  id: string;
  scientific_name: string;
  rank: string;
}

export interface SpeciesTaxon {
  id: string;
  scientific_name: string;
  rank: string;
  is_primary: boolean;
}

export interface Species {
  id: string;
  status: string;
  merged_into: string | null;
  replaced_by: string[];
  name: string | null;
  names: Record<string, string>;
  has_breeds: boolean;
  taxa: SpeciesTaxon[];
  external_refs: ExternalRef[];
}

export interface Breed {
  id: string;
  species_id: string;
  kind: string;
  status: string;
  merged_into: string | null;
  replaced_by: string[];
  name: string | null;
  names: Record<string, string>;
  external_refs: ExternalRef[];
}

export interface Taxon {
  id: string;
  scientific_name: string;
  authorship: string | null;
  rank: string;
  status: string;
  merged_into: string | null;
  replaced_by: string[];
  name: string;
  names: Record<string, string>;
  synonyms: string[];
  parent: ParentRef | null;
  external_refs: ExternalRef[];
}

export interface BloodGroup {
  id: string;
  name: string;
  kind: string;
  parent_id: string | null;
  classification: string;
  evidence: string;
  source_url: string;
  verified_on: string;
  results: string[];
}

export interface BloodGroupPage {
  species_id: string;
  covered: boolean;
  coverage: string;
  evidence_status: string;
  completeness: string;
  source_url: string | null;
  additional_source_urls: string[];
  verified_on: string | null;
  note: string | null;
  data: BloodGroup[];
  next_cursor: string | null;
}

export interface ColorSource { system: string; kind: string; url: string }
export interface AnimalColor {
  id: string;
  name: string;
  names: Record<string, string>;
  category: string;
  sources: ColorSource[];
}
export interface ColorPage {
  species_id: string | null;
  breed_id: string | null;
  fallback: boolean;
  data: AnimalColor[];
  next_cursor: string | null;
}

export interface Profile {
  sources: string[];
  species_id: string;
  breed_id?: string | null;
  ci95_high?: number | null;
  ci95_low?: number | null;
  code?: string | null;
  max_kg_exclusive?: number | null;
  max_months_exclusive?: number | null;
  mean_cm?: number | null;
  mean_kg?: number | null;
  median_kg?: number | null;
  min_age_months?: number | null;
  min_kg?: number | null;
  min_months?: number | null;
  name?: string | null;
  names?: Record<string, string> | null;
  observed_max_cm?: number | null;
  observed_min_cm?: number | null;
  p25_kg?: number | null;
  p75_kg?: number | null;
  population?: string | null;
  sample_size?: number | null;
  scheme?: string | null;
  sd_cm?: number | null;
  sd_kg?: number | null;
  sex?: string | null;
  years_at_birth?: number | null;
}
