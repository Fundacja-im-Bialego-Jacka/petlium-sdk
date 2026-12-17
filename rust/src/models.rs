use serde::Deserialize;
use std::collections::BTreeMap;

#[derive(Debug, Deserialize)]
pub struct ExternalRef {
    pub system: String,
    pub value: String,
    pub url: Option<String>,
}

#[derive(Debug, Deserialize)]
pub struct ParentRef {
    pub id: String,
    pub scientific_name: String,
    pub rank: String,
}

#[derive(Debug, Deserialize)]
pub struct SpeciesTaxon {
    pub id: String,
    pub scientific_name: String,
    pub rank: String,
    pub is_primary: bool,
}

#[derive(Debug, Deserialize)]
pub struct Species {
    pub id: String,
    pub status: String,
    pub merged_into: Option<String>,
    pub replaced_by: Vec<String>,
    pub name: Option<String>,
    pub names: BTreeMap<String, String>,
    pub has_breeds: bool,
    pub taxa: Vec<SpeciesTaxon>,
    pub external_refs: Vec<ExternalRef>,
}

#[derive(Debug, Deserialize)]
pub struct Breed {
    pub id: String,
    pub species_id: String,
    pub kind: String,
    pub status: String,
    pub merged_into: Option<String>,
    pub replaced_by: Vec<String>,
    pub name: Option<String>,
    pub names: BTreeMap<String, String>,
    pub external_refs: Vec<ExternalRef>,
}

#[derive(Debug, Deserialize)]
pub struct Taxon {
    pub id: String,
    pub scientific_name: String,
    pub authorship: Option<String>,
    pub rank: String,
    pub status: String,
    pub merged_into: Option<String>,
    pub replaced_by: Vec<String>,
    pub name: String,
    pub names: BTreeMap<String, String>,
    pub synonyms: Vec<String>,
    pub parent: Option<ParentRef>,
    pub external_refs: Vec<ExternalRef>,
}

#[derive(Debug, Deserialize)]
pub struct BloodGroup {
    pub id: String,
    pub name: String,
    pub kind: String,
    pub parent_id: Option<String>,
    pub classification: String,
    pub evidence: String,
    pub source_url: String,
    pub verified_on: String,
    pub results: Vec<String>,
}

#[derive(Debug, Deserialize)]
pub struct BloodGroupPage {
    pub species_id: String,
    pub covered: bool,
    pub coverage: String,
    pub evidence_status: String,
    pub completeness: String,
    pub source_url: Option<String>,
    pub additional_source_urls: Vec<String>,
    pub verified_on: Option<String>,
    pub note: Option<String>,
    pub data: Vec<BloodGroup>,
    pub next_cursor: Option<String>,
}

#[derive(Debug, Deserialize)]
pub struct ColorSource {
    pub system: String,
    pub kind: String,
    pub url: String,
}

#[derive(Debug, Deserialize)]
pub struct AnimalColor {
    pub id: String,
    pub name: String,
    pub names: BTreeMap<String, String>,
    pub category: String,
    pub sources: Vec<ColorSource>,
}

#[derive(Debug, Deserialize)]
pub struct ColorPage {
    pub species_id: Option<String>,
    pub breed_id: Option<String>,
    pub fallback: bool,
    pub data: Vec<AnimalColor>,
    pub next_cursor: Option<String>,
}

#[derive(Debug, Deserialize)]
pub struct Profile {
    pub sources: Vec<String>,
    pub species_id: String,
    pub breed_id: Option<String>,
    pub ci95_high: Option<f64>,
    pub ci95_low: Option<f64>,
    pub code: Option<String>,
    pub max_kg_exclusive: Option<f64>,
    pub max_months_exclusive: Option<i32>,
    pub mean_cm: Option<f64>,
    pub mean_kg: Option<f64>,
    pub median_kg: Option<f64>,
    pub min_age_months: Option<i32>,
    pub min_kg: Option<f64>,
    pub min_months: Option<i32>,
    pub name: Option<String>,
    pub names: Option<BTreeMap<String, String>>,
    pub observed_max_cm: Option<f64>,
    pub observed_min_cm: Option<f64>,
    pub p25_kg: Option<f64>,
    pub p75_kg: Option<f64>,
    pub population: Option<String>,
    pub sample_size: Option<i32>,
    pub scheme: Option<String>,
    pub sd_cm: Option<f64>,
    pub sd_kg: Option<f64>,
    pub sex: Option<String>,
    pub years_at_birth: Option<f64>,
}
