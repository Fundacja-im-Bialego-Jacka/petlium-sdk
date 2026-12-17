//! Synchronous Petlium v1 client. Create once and reuse across requests.
mod models;
pub use models::*;
use reqwest::{Url, blocking::Client as Http, header::RETRY_AFTER, redirect::Policy};
use serde::{Deserialize, de::DeserializeOwned};
use std::{env, time::Duration};

#[derive(Debug, thiserror::Error)]
pub enum Error {
    #[error("invalid Petlium key or API origin")]
    Configuration,
    #[error("invalid Petlium ID")]
    InvalidId,
    #[error("Petlium HTTP {status}")]
    Api {
        status: u16,
        retry_after: Option<String>,
    },
    #[error(transparent)]
    Request(#[from] reqwest::Error),
}

#[derive(Debug, Deserialize)]
pub struct Page<T> {
    pub data: Vec<T>,
    pub next_cursor: Option<String>,
}

pub struct Client {
    http: Http,
    key: String,
    origin: String,
}

impl Client {
    pub fn from_env() -> Result<Self, Error> {
        let key = match env::var("PETLIUM_API_KEY") {
            Ok(value) => value,
            Err(env::VarError::NotPresent) => String::new(),
            Err(_) => return Err(Error::Configuration),
        };
        Self::new(
            &key,
            &env::var("PETLIUM_API_URL").unwrap_or_else(|_| "https://api.petlium.dev".into()),
        )
    }

    pub fn new(key: &str, origin: &str) -> Result<Self, Error> {
        let url = Url::parse(origin).map_err(|_| Error::Configuration)?;
        let local = matches!(url.host_str(), Some("localhost" | "127.0.0.1"));
        if !key.bytes().all(|b| b.is_ascii_graphic())
            || !(url.scheme() == "https" || (url.scheme() == "http" && local))
        {
            return Err(Error::Configuration);
        }
        Ok(Self {
            http: Http::builder()
                .timeout(Duration::from_secs(10))
                .redirect(Policy::none())
                .build()?,
            key: key.into(),
            origin: url.origin().ascii_serialization(),
        })
    }

    fn get<T: DeserializeOwned>(&self, path: &str, filters: &[(&str, &str)]) -> Result<T, Error> {
        let mut request = self
            .http
            .get(format!("{}/v1/{path}", self.origin))
            .query(filters);
        if !self.key.is_empty() {
            request = request.bearer_auth(&self.key);
        }
        let response = request.send()?;
        if response.status() != 200 {
            return Err(Error::Api {
                status: response.status().as_u16(),
                retry_after: response
                    .headers()
                    .get(RETRY_AFTER)
                    .and_then(|v| v.to_str().ok())
                    .map(String::from),
            });
        }
        Ok(response.json()?)
    }

    pub fn list_species(&self, filters: &[(&str, &str)]) -> Result<Page<Species>, Error> {
        self.get("species", filters)
    }

    pub fn get_species(&self, id: &str, filters: &[(&str, &str)]) -> Result<Species, Error> {
        self.get(&format!("species/{}", segment(id)?), filters)
    }

    pub fn list_breeds(&self, id: &str, filters: &[(&str, &str)]) -> Result<Page<Breed>, Error> {
        self.get(&format!("species/{}/breeds", segment(id)?), filters)
    }

    pub fn get_breed(&self, id: &str, filters: &[(&str, &str)]) -> Result<Breed, Error> {
        self.get(&format!("breeds/{}", segment(id)?), filters)
    }

    pub fn list_taxa(&self, filters: &[(&str, &str)]) -> Result<Page<Taxon>, Error> {
        self.get("taxa", filters)
    }

    pub fn get_taxon(&self, id: &str, filters: &[(&str, &str)]) -> Result<Taxon, Error> {
        self.get(&format!("taxa/{}", segment(id)?), filters)
    }

    pub fn list_animal_colors(&self, filters: &[(&str, &str)]) -> Result<ColorPage, Error> {
        self.get("animal-colors", filters)
    }

    pub fn list_animal_measurements(
        &self,
        filters: &[(&str, &str)],
    ) -> Result<Page<Profile>, Error> {
        self.get("animal-measurements", filters)
    }

    pub fn list_animal_sizes(&self, filters: &[(&str, &str)]) -> Result<Page<Profile>, Error> {
        self.get("animal-sizes", filters)
    }

    pub fn list_life_expectancy(&self, filters: &[(&str, &str)]) -> Result<Page<Profile>, Error> {
        self.get("life-expectancy", filters)
    }

    pub fn list_life_stages(&self, filters: &[(&str, &str)]) -> Result<Page<Profile>, Error> {
        self.get("life-stages", filters)
    }

    pub fn list_coat_types(&self, filters: &[(&str, &str)]) -> Result<Page<Profile>, Error> {
        self.get("coat-types", filters)
    }

    pub fn list_eye_colors(&self, filters: &[(&str, &str)]) -> Result<Page<Profile>, Error> {
        self.get("eye-colors", filters)
    }

    pub fn list_distinctive_features(
        &self,
        filters: &[(&str, &str)],
    ) -> Result<Page<Profile>, Error> {
        self.get("distinctive-features", filters)
    }

    pub fn list_blood_groups(
        &self,
        id: &str,
        filters: &[(&str, &str)],
    ) -> Result<BloodGroupPage, Error> {
        self.get(&format!("species/{}/blood-groups", segment(id)?), filters)
    }
}
fn segment(id: &str) -> Result<&str, Error> {
    if id.len() == 24
        && id.as_bytes()[0].is_ascii_lowercase()
        && id
            .bytes()
            .all(|b| b.is_ascii_lowercase() || b.is_ascii_digit())
    {
        Ok(id)
    } else {
        Err(Error::InvalidId)
    }
}
