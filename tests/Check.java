import dev.petlium.Client;
import java.util.HashMap;
import java.util.Map;

class Check {
    public static void main(String[] args) throws Exception {
        var c = new Client();
        var filters = new HashMap<>(Map.of("q", "żółć & +", "has_breeds", "true", "lang", "pl", "limit", "1"));
        var page = c.listSpecies(filters);
        var id = page.data().get(0).id();
        if (!"Pies".equals(page.data().get(0).name())) throw new AssertionError();
        filters.put("cursor", page.next_cursor());
        c.listSpecies(filters);
        c.getSpecies(id, Map.of("lang", "pl"));
        c.listBreeds(id, Map.of("kind", "mixed"));
        c.getBreed(id, Map.of());
        c.listTaxa(Map.of("rank", "genus"));
        c.getTaxon(id, Map.of());
        var catalog = c.listBloodGroups(id, Map.of("group_id", "a/b"));
        if (!"unknown".equals(catalog.evidence_status())) throw new AssertionError();
        var colors = c.listAnimalColors(Map.of("breed_id", id, "category", "coat", "strict", "true"));
        if (!"coat".equals(colors.data().get(0).category())) throw new AssertionError();
        var query = Map.of("species_id", id, "lang", "pl", "limit", "1");
        for (var profile : java.util.List.of(
                c.listAnimalMeasurements(query),
                c.listAnimalSizes(query),
                c.listLifeExpectancy(query),
                c.listLifeStages(query),
                c.listCoatTypes(query),
                c.listEyeColors(query),
                c.listDistinctiveFeatures(query))) {
            if (!"fixture".equals(profile.data().get(0).sources().get(0))
                    || !"a+b=/&".equals(profile.next_cursor())) throw new AssertionError();
        }
        for (int status : new int[]{429, 302}) {
            try {
                c.listSpecies(Map.of());
                throw new AssertionError();
            } catch (Client.ApiException e) {
                if (e.status != status || (status == 429 && !"17".equals(e.retryAfter))) throw e;
            }
        }
    }
}
