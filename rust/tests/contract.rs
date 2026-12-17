use petlium::{Client, Error};

#[test]
#[ignore = "run via tests/check.py"]
fn contract() -> Result<(), Error> {
    let c = Client::from_env()?;
    let mut filters = vec![
        ("q", "żółć & +"),
        ("has_breeds", "true"),
        ("lang", "pl"),
        ("limit", "1"),
    ];
    let page = c.list_species(&filters)?;
    let id = &page.data[0].id;
    assert_eq!(page.data[0].name.as_deref(), Some("Pies"));
    filters.push(("cursor", page.next_cursor.as_deref().unwrap()));
    c.list_species(&filters)?;
    c.get_species(id, &[("lang", "pl")])?;
    c.list_breeds(id, &[("kind", "mixed")])?;
    c.get_breed(id, &[])?;
    c.list_taxa(&[("rank", "genus")])?;
    c.get_taxon(id, &[])?;
    let catalog = c.list_blood_groups(id, &[("group_id", "a/b")])?;
    assert_eq!(catalog.evidence_status, "unknown");
    let colors =
        c.list_animal_colors(&[("breed_id", id), ("category", "coat"), ("strict", "true")])?;
    assert_eq!(colors.data[0].category, "coat");
    let query = &[("species_id", id.as_str()), ("lang", "pl"), ("limit", "1")];
    for profile in [
        c.list_animal_measurements(query)?,
        c.list_animal_sizes(query)?,
        c.list_life_expectancy(query)?,
        c.list_life_stages(query)?,
        c.list_coat_types(query)?,
        c.list_eye_colors(query)?,
        c.list_distinctive_features(query)?,
    ] {
        assert_eq!(profile.data[0].sources, ["fixture"]);
        assert_eq!(profile.next_cursor.as_deref(), Some("a+b=/&"));
    }
    for expected in [429, 302] {
        let Err(Error::Api {
            status,
            retry_after,
        }) = c.list_species(&[])
        else {
            panic!("expected HTTP failure")
        };
        assert_eq!(status, expected);
        if expected == 429 {
            assert_eq!(retry_after.as_deref(), Some("17"));
        }
    }
    Ok(())
}
