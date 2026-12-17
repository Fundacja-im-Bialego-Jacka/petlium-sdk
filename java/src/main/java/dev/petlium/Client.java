package dev.petlium;

import com.google.gson.Gson;
import com.google.gson.reflect.TypeToken;
import dev.petlium.Models.*;
import java.io.IOException;
import java.net.URI;
import java.net.URLEncoder;
import java.net.http.HttpClient;
import java.net.http.HttpRequest;
import java.net.http.HttpResponse;
import java.nio.charset.StandardCharsets;
import java.time.Duration;
import java.util.Map;
import java.util.StringJoiner;

public final class Client {
    public static final class ApiException extends IOException {
        public final int status;
        public final String retryAfter;

        private ApiException(HttpResponse<?> response) {
            super("Petlium HTTP " + response.statusCode());
            status = response.statusCode();
            retryAfter = response.headers().firstValue("Retry-After").orElse(null);
        }
    }

    private final String key;
    private final URI origin;
    private final Gson gson = new Gson();
    private final HttpClient http = HttpClient.newBuilder()
        .connectTimeout(Duration.ofSeconds(10)).followRedirects(HttpClient.Redirect.NEVER).build();

    public Client() {
        this(System.getenv("PETLIUM_API_KEY"),
            System.getenv().getOrDefault("PETLIUM_API_URL", "https://api.petlium.dev"));
    }

    public Client(String key, String baseUrl) {
        if (key != null && !key.matches("[!-~]*")) throw new IllegalArgumentException("Invalid Petlium key");
        origin = URI.create(baseUrl);
        boolean local = "localhost".equals(origin.getHost()) || "127.0.0.1".equals(origin.getHost());
        if (origin.getHost() == null || !("https".equals(origin.getScheme()) ||
                (local && "http".equals(origin.getScheme())))) {
            throw new IllegalArgumentException("Use HTTPS or local development HTTP");
        }
        this.key = key;
    }

    private static String segment(String id) {
        if (!id.matches("[a-z][a-z0-9]{23}")) throw new IllegalArgumentException("Invalid Petlium ID");
        return id;
    }

    private static String encode(String value) {
        return URLEncoder.encode(value, StandardCharsets.UTF_8);
    }

    private <T> T get(String path, Map<String, String> filters, TypeToken<T> type)
            throws IOException, InterruptedException {
        var query = new StringJoiner("&", "?", "").setEmptyValue("");
        filters.forEach((k, v) -> query.add(encode(k) + "=" + encode(v)));
        var builder = HttpRequest.newBuilder(origin.resolve("/v1/" + path + query))
            .timeout(Duration.ofSeconds(10));
        if (key != null && !key.isEmpty()) builder.header("Authorization", "Bearer " + key);
        var response = http.send(builder.build(), HttpResponse.BodyHandlers.ofString(StandardCharsets.UTF_8));
        if (response.statusCode() != 200) throw new ApiException(response);
        return gson.fromJson(response.body(), type);
    }

    public Page<Species> listSpecies(Map<String, String> filters)
            throws IOException, InterruptedException {
        return get("species", filters, new TypeToken<Page<Species>>() {});
    }

    public Species getSpecies(String id, Map<String, String> filters)
            throws IOException, InterruptedException {
        return get("species/" + segment(id), filters, new TypeToken<Species>() {});
    }

    public Page<Breed> listBreeds(String id, Map<String, String> filters)
            throws IOException, InterruptedException {
        return get("species/" + segment(id) + "/breeds", filters, new TypeToken<Page<Breed>>() {});
    }

    public Breed getBreed(String id, Map<String, String> filters)
            throws IOException, InterruptedException {
        return get("breeds/" + segment(id), filters, new TypeToken<Breed>() {});
    }

    public Page<Taxon> listTaxa(Map<String, String> filters)
            throws IOException, InterruptedException {
        return get("taxa", filters, new TypeToken<Page<Taxon>>() {});
    }

    public Taxon getTaxon(String id, Map<String, String> filters)
            throws IOException, InterruptedException {
        return get("taxa/" + segment(id), filters, new TypeToken<Taxon>() {});
    }

    public ColorPage listAnimalColors(Map<String, String> filters)
            throws IOException, InterruptedException {
        return get("animal-colors", filters, new TypeToken<ColorPage>() {});
    }

    public Page<Profile> listAnimalMeasurements(Map<String, String> filters)
            throws IOException, InterruptedException {
        return get("animal-measurements", filters, new TypeToken<Page<Profile>>() {});
    }

    public Page<Profile> listAnimalSizes(Map<String, String> filters)
            throws IOException, InterruptedException {
        return get("animal-sizes", filters, new TypeToken<Page<Profile>>() {});
    }

    public Page<Profile> listLifeExpectancy(Map<String, String> filters)
            throws IOException, InterruptedException {
        return get("life-expectancy", filters, new TypeToken<Page<Profile>>() {});
    }

    public Page<Profile> listLifeStages(Map<String, String> filters)
            throws IOException, InterruptedException {
        return get("life-stages", filters, new TypeToken<Page<Profile>>() {});
    }

    public Page<Profile> listCoatTypes(Map<String, String> filters)
            throws IOException, InterruptedException {
        return get("coat-types", filters, new TypeToken<Page<Profile>>() {});
    }

    public Page<Profile> listEyeColors(Map<String, String> filters)
            throws IOException, InterruptedException {
        return get("eye-colors", filters, new TypeToken<Page<Profile>>() {});
    }

    public Page<Profile> listDistinctiveFeatures(Map<String, String> filters)
            throws IOException, InterruptedException {
        return get("distinctive-features", filters, new TypeToken<Page<Profile>>() {});
    }

    public BloodGroupPage listBloodGroups(String id, Map<String, String> filters)
            throws IOException, InterruptedException {
        return get("species/" + segment(id) + "/blood-groups", filters, new TypeToken<BloodGroupPage>() {});
    }
}
