require_relative "../ruby/lib/petlium"

c = Petlium::Client.new
filters = { q: "żółć & +", has_breeds: true, lang: "pl", limit: 1 }
page = c.list_species(**filters)
id = page["data"].first["id"]
raise unless page["data"].first["name"] == "Pies"
c.list_species(**filters, cursor: page["next_cursor"])
c.get_species(id, lang: "pl")
c.list_breeds(id, kind: "mixed")
c.get_breed(id)
c.list_taxa(rank: "genus")
c.get_taxon(id)
raise unless c.list_blood_groups(id, group_id: "a/b")["evidence_status"] == "unknown"
raise unless c.list_animal_colors(breed_id: id, category: "coat", strict: true)["data"].first["category"] == "coat"
%i[
  list_animal_measurements
  list_animal_sizes
  list_life_expectancy
  list_life_stages
  list_coat_types
  list_eye_colors
  list_distinctive_features
].each do |method|
  page = c.public_send(method, species_id: id, lang: "pl", limit: 1)
  raise unless page["data"].first["sources"] == ["fixture"] && page["next_cursor"] == "a+b=/&"
end
[429, 302].each do |status|
  begin
    c.list_species
    raise "Expected HTTP failure"
  rescue Petlium::ApiError => e
    raise unless e.status == status && (status != 429 || e.retry_after == "17")
  end
end
