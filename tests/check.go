package main

import (
	"context"
	p "github.com/Fundacja-im-Bialego-Jacka/petlium-sdk/go"
)

func check(err error) {
	if err != nil {
		panic(err)
	}
}

func main() {
	ctx := context.Background()
	c, err := p.FromEnv()
	check(err)
	f := p.Filters{"q": "żółć & +", "lang": "pl", "limit": "1", "has_breeds": "true"}
	page, err := c.ListSpecies(ctx, f)
	check(err)
	id := page.Data[0].ID
	if *page.Data[0].Name != "Pies" {
		panic("name")
	}
	f["cursor"] = *page.NextCursor
	_, err = c.ListSpecies(ctx, f)
	check(err)
	_, err = c.GetSpecies(ctx, id, p.Filters{"lang": "pl"})
	check(err)
	_, err = c.ListBreeds(ctx, id, p.Filters{"kind": "mixed"})
	check(err)
	_, err = c.GetBreed(ctx, id, nil)
	check(err)
	_, err = c.ListTaxa(ctx, p.Filters{"rank": "genus"})
	check(err)
	_, err = c.GetTaxon(ctx, id, nil)
	check(err)
	catalog, err := c.ListBloodGroups(ctx, id, p.Filters{"group_id": "a/b"})
	check(err)
	if catalog.EvidenceStatus != "unknown" {
		panic("evidence")
	}
	colors, err := c.ListAnimalColors(ctx, p.Filters{"breed_id": id, "category": "coat", "strict": "true"})
	check(err)
	if colors.Data[0].Category != "coat" {
		panic("color")
	}
	for _, lookup := range []func(context.Context, p.Filters) (p.ProfilePage, error){
		c.ListAnimalMeasurements,
		c.ListAnimalSizes,
		c.ListLifeExpectancy,
		c.ListLifeStages,
		c.ListCoatTypes,
		c.ListEyeColors,
		c.ListDistinctiveFeatures,
	} {
		page, err := lookup(ctx, p.Filters{"species_id": id, "lang": "pl", "limit": "1"})
		check(err)
		if page.Data[0].Sources[0] != "fixture" || *page.NextCursor != "a+b=/&" {
			panic("profile")
		}
	}
	for _, status := range []int{429, 302} {
		_, err = c.ListSpecies(ctx, nil)
		e, ok := err.(*p.APIError)
		if !ok || e.Status != status || (status == 429 && e.RetryAfter != "17") {
			panic("unexpected HTTP result")
		}
	}
}
