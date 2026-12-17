# Petlium for Java

With JDK 17+, run `mvn install` in this directory. Add the dependency to your application's Maven project.

```xml
<dependency>
  <groupId>dev.petlium</groupId>
  <artifactId>petlium</artifactId>
  <version>0.1.0</version>
</dependency>
```

```java
import dev.petlium.Client;
import java.util.Map;

class Search {
    public static void main(String[] args) throws Exception {
        var client = new Client();
        var page = client.listSpecies(Map.of("q", "dog", "lang", "pl", "limit", "5"));
        for (var species : page.data()) {
            System.out.println(species.id() + " " + species.name());
        }
    }
}
```

The SDK connects to `https://api.petlium.dev` by default. No API key is required. Optionally set `PETLIUM_API_KEY` on your server to track usage under your partner account. Only override `PETLIUM_API_URL` with a trusted origin.
