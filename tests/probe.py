from petlium import Client, PetliumError

c = Client()
filters = dict(q="żółć & +", has_breeds=True, lang="pl", limit=1)
page = c.list_species(**filters)
assert page["data"][0]["name"] == "Pies"
sid = page["data"][0]["id"]
c.list_species(**filters, cursor=page["next_cursor"])
c.get_species(sid, lang="pl")
c.list_breeds(sid, kind="mixed")
c.get_breed(sid)
c.list_taxa(rank="genus")
c.get_taxon(sid)
assert c.list_blood_groups(sid, group_id="a/b")["evidence_status"] == "unknown"
assert c.list_animal_colors(breed_id=sid, category="coat", strict=True)["data"][0]["category"] == "coat"
for lookup in (
    c.list_animal_measurements,
    c.list_animal_sizes,
    c.list_life_expectancy,
    c.list_life_stages,
    c.list_coat_types,
    c.list_eye_colors,
    c.list_distinctive_features,
):
    profile = lookup(species_id=sid, lang="pl", limit=1)
    assert profile["data"][0]["sources"] == ["fixture"]
    assert profile["next_cursor"] == "a+b=/&"
for status in (429, 302):
    try:
        c.list_species()
    except PetliumError as e:
        assert e.status == status and (status != 429 or e.retry_after == "17")
    else:
        raise AssertionError("Expected HTTP failure")
