// Package petlium implements the Petlium v1 reference API.
package petlium

import (
	"context"
	"encoding/json"
	"fmt"
	"net/http"
	"net/url"
	"os"
	"regexp"
	"time"
)

type Client struct {
	key, origin string
	http        *http.Client
}

type APIError struct {
	Status     int
	RetryAfter string
}

func (e *APIError) Error() string { return fmt.Sprintf("Petlium HTTP %d", e.Status) }

var validKey = regexp.MustCompile("^[!-~]+$")
var validID = regexp.MustCompile("^[a-z][a-z0-9]{23}$")

func FromEnv() (*Client, error) {
	return New(os.Getenv("PETLIUM_API_KEY"), os.Getenv("PETLIUM_API_URL"))
}

func New(key, origin string) (*Client, error) {
	if key != "" && !validKey.MatchString(key) {
		return nil, fmt.Errorf("invalid Petlium key")
	}
	if origin == "" {
		origin = "https://api.petlium.dev"
	}
	u, err := url.Parse(origin)
	if err != nil || u.Hostname() == "" || !(u.Scheme == "https" || (u.Scheme == "http" && (u.Hostname() == "localhost" || u.Hostname() == "127.0.0.1"))) {
		return nil, fmt.Errorf("use HTTPS or local development HTTP")
	}
	return &Client{key, u.Scheme + "://" + u.Host, &http.Client{
		Timeout:       10 * time.Second,
		CheckRedirect: func(*http.Request, []*http.Request) error { return http.ErrUseLastResponse },
	}}, nil
}

// Filters uses API query names. Pass nil for defaults.
type Filters map[string]string

func (c *Client) get(ctx context.Context, path string, filters Filters, out interface{}) error {
	q := url.Values{}
	for k, v := range filters {
		q.Set(k, v)
	}
	req, err := http.NewRequestWithContext(ctx, http.MethodGet, c.origin+"/v1/"+path, nil)
	if err != nil {
		return err
	}
	req.URL.RawQuery = q.Encode()
	if c.key != "" {
		req.Header.Set("Authorization", "Bearer "+c.key)
	}
	r, err := c.http.Do(req)
	if err != nil {
		return err
	}
	defer r.Body.Close()
	if r.StatusCode != 200 {
		return &APIError{r.StatusCode, r.Header.Get("Retry-After")}
	}
	return json.NewDecoder(r.Body).Decode(out)
}

type SpeciesPage struct {
	Data       []Species `json:"data"`
	NextCursor *string   `json:"next_cursor"`
}

func (c *Client) ListSpecies(ctx context.Context, filters Filters) (SpeciesPage, error) {
	var out SpeciesPage
	err := c.get(ctx, "species", filters, &out)
	return out, err
}

func (c *Client) GetSpecies(ctx context.Context, id string, filters Filters) (Species, error) {
	var out Species
	if !validID.MatchString(id) {
		return out, fmt.Errorf("invalid Petlium ID")
	}
	err := c.get(ctx, "species/"+id, filters, &out)
	return out, err
}

type BreedPage struct {
	Data       []Breed `json:"data"`
	NextCursor *string `json:"next_cursor"`
}

func (c *Client) ListBreeds(ctx context.Context, id string, filters Filters) (BreedPage, error) {
	var out BreedPage
	if !validID.MatchString(id) {
		return out, fmt.Errorf("invalid Petlium ID")
	}
	err := c.get(ctx, "species/"+id+"/breeds", filters, &out)
	return out, err
}

func (c *Client) GetBreed(ctx context.Context, id string, filters Filters) (Breed, error) {
	var out Breed
	if !validID.MatchString(id) {
		return out, fmt.Errorf("invalid Petlium ID")
	}
	err := c.get(ctx, "breeds/"+id, filters, &out)
	return out, err
}

type TaxonPage struct {
	Data       []Taxon `json:"data"`
	NextCursor *string `json:"next_cursor"`
}

func (c *Client) ListTaxa(ctx context.Context, filters Filters) (TaxonPage, error) {
	var out TaxonPage
	err := c.get(ctx, "taxa", filters, &out)
	return out, err
}

func (c *Client) GetTaxon(ctx context.Context, id string, filters Filters) (Taxon, error) {
	var out Taxon
	if !validID.MatchString(id) {
		return out, fmt.Errorf("invalid Petlium ID")
	}
	err := c.get(ctx, "taxa/"+id, filters, &out)
	return out, err
}

type ProfilePage struct {
	Data       []Profile `json:"data"`
	NextCursor *string   `json:"next_cursor"`
}

func (c *Client) ListAnimalColors(ctx context.Context, filters Filters) (ColorPage, error) {
	var out ColorPage
	err := c.get(ctx, "animal-colors", filters, &out)
	return out, err
}

func (c *Client) ListAnimalMeasurements(ctx context.Context, filters Filters) (ProfilePage, error) {
	var out ProfilePage
	err := c.get(ctx, "animal-measurements", filters, &out)
	return out, err
}

func (c *Client) ListAnimalSizes(ctx context.Context, filters Filters) (ProfilePage, error) {
	var out ProfilePage
	err := c.get(ctx, "animal-sizes", filters, &out)
	return out, err
}

func (c *Client) ListLifeExpectancy(ctx context.Context, filters Filters) (ProfilePage, error) {
	var out ProfilePage
	err := c.get(ctx, "life-expectancy", filters, &out)
	return out, err
}

func (c *Client) ListLifeStages(ctx context.Context, filters Filters) (ProfilePage, error) {
	var out ProfilePage
	err := c.get(ctx, "life-stages", filters, &out)
	return out, err
}

func (c *Client) ListCoatTypes(ctx context.Context, filters Filters) (ProfilePage, error) {
	var out ProfilePage
	err := c.get(ctx, "coat-types", filters, &out)
	return out, err
}

func (c *Client) ListEyeColors(ctx context.Context, filters Filters) (ProfilePage, error) {
	var out ProfilePage
	err := c.get(ctx, "eye-colors", filters, &out)
	return out, err
}

func (c *Client) ListDistinctiveFeatures(ctx context.Context, filters Filters) (ProfilePage, error) {
	var out ProfilePage
	err := c.get(ctx, "distinctive-features", filters, &out)
	return out, err
}

func (c *Client) ListBloodGroups(ctx context.Context, id string, filters Filters) (BloodGroupPage, error) {
	var out BloodGroupPage
	if !validID.MatchString(id) {
		return out, fmt.Errorf("invalid Petlium ID")
	}
	err := c.get(ctx, "species/"+id+"/blood-groups", filters, &out)
	return out, err
}
