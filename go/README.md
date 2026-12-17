# Petlium for Go

From your application module, point Go at this checkout.

```sh
go mod edit -replace github.com/Fundacja-im-Bialego-Jacka/petlium-sdk/go=/path/to/petlium-sdk/go
go get github.com/Fundacja-im-Bialego-Jacka/petlium-sdk/go
```

```go
package main

import (
    "context"
    "fmt"
    "log"
    "github.com/Fundacja-im-Bialego-Jacka/petlium-sdk/go"
)

func main() {
    client, err := petlium.FromEnv()
    if err != nil { log.Fatal(err) }
    page, err := client.ListSpecies(context.Background(), petlium.Filters{
        "q": "dog", "lang": "pl", "limit": "5",
    })
    if err != nil { log.Fatal(err) }
    for _, species := range page.Data {
        if species.Name != nil { fmt.Println(species.ID, *species.Name) }
    }
}
```

The SDK connects to `https://api.petlium.dev` by default. No API key is required. Optionally set `PETLIUM_API_KEY` on your server to track usage under your partner account. Only override `PETLIUM_API_URL` with a trusted origin.
