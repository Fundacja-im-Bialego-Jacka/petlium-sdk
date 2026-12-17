package petlium

type ExternalRef struct {
	System string  `json:"system"`
	Value  string  `json:"value"`
	URL    *string `json:"url"`
}

type ParentRef struct {
	ID             string `json:"id"`
	ScientificName string `json:"scientific_name"`
	Rank           string `json:"rank"`
}

type SpeciesTaxon struct {
	ID             string `json:"id"`
	ScientificName string `json:"scientific_name"`
	Rank           string `json:"rank"`
	IsPrimary      bool   `json:"is_primary"`
}

type Species struct {
	ID           string            `json:"id"`
	Status       string            `json:"status"`
	MergedInto   *string           `json:"merged_into"`
	ReplacedBy   []string          `json:"replaced_by"`
	Name         *string           `json:"name"`
	Names        map[string]string `json:"names"`
	HasBreeds    bool              `json:"has_breeds"`
	Taxa         []SpeciesTaxon    `json:"taxa"`
	ExternalRefs []ExternalRef     `json:"external_refs"`
}

type Breed struct {
	ID           string            `json:"id"`
	SpeciesID    string            `json:"species_id"`
	Kind         string            `json:"kind"`
	Status       string            `json:"status"`
	MergedInto   *string           `json:"merged_into"`
	ReplacedBy   []string          `json:"replaced_by"`
	Name         *string           `json:"name"`
	Names        map[string]string `json:"names"`
	ExternalRefs []ExternalRef     `json:"external_refs"`
}

type Taxon struct {
	ID             string            `json:"id"`
	ScientificName string            `json:"scientific_name"`
	Authorship     *string           `json:"authorship"`
	Rank           string            `json:"rank"`
	Status         string            `json:"status"`
	MergedInto     *string           `json:"merged_into"`
	ReplacedBy     []string          `json:"replaced_by"`
	Name           string            `json:"name"`
	Names          map[string]string `json:"names"`
	Synonyms       []string          `json:"synonyms"`
	Parent         *ParentRef        `json:"parent"`
	ExternalRefs   []ExternalRef     `json:"external_refs"`
}

type BloodGroup struct {
	ID             string   `json:"id"`
	Name           string   `json:"name"`
	Kind           string   `json:"kind"`
	ParentID       *string  `json:"parent_id"`
	Classification string   `json:"classification"`
	Evidence       string   `json:"evidence"`
	SourceURL      string   `json:"source_url"`
	VerifiedOn     string   `json:"verified_on"`
	Results        []string `json:"results"`
}

type BloodGroupPage struct {
	SpeciesID            string       `json:"species_id"`
	Covered              bool         `json:"covered"`
	Coverage             string       `json:"coverage"`
	EvidenceStatus       string       `json:"evidence_status"`
	Completeness         string       `json:"completeness"`
	SourceURL            *string      `json:"source_url"`
	AdditionalSourceURLS []string     `json:"additional_source_urls"`
	VerifiedOn           *string      `json:"verified_on"`
	Note                 *string      `json:"note"`
	Data                 []BloodGroup `json:"data"`
	NextCursor           *string      `json:"next_cursor"`
}

type ColorSource struct {
	System string `json:"system"`
	Kind   string `json:"kind"`
	URL    string `json:"url"`
}

type AnimalColor struct {
	ID       string            `json:"id"`
	Name     string            `json:"name"`
	Names    map[string]string `json:"names"`
	Category string            `json:"category"`
	Sources  []ColorSource     `json:"sources"`
}

type ColorPage struct {
	SpeciesID  *string       `json:"species_id"`
	BreedID    *string       `json:"breed_id"`
	Fallback   bool          `json:"fallback"`
	Data       []AnimalColor `json:"data"`
	NextCursor *string       `json:"next_cursor"`
}

type Profile struct {
	Sources            []string          `json:"sources"`
	SpeciesID          string            `json:"species_id"`
	BreedID            *string           `json:"breed_id"`
	CI95High           *float64          `json:"ci95_high"`
	CI95Low            *float64          `json:"ci95_low"`
	Code               *string           `json:"code"`
	MaxKgExclusive     *float64          `json:"max_kg_exclusive"`
	MaxMonthsExclusive *int              `json:"max_months_exclusive"`
	MeanCm             *float64          `json:"mean_cm"`
	MeanKg             *float64          `json:"mean_kg"`
	MedianKg           *float64          `json:"median_kg"`
	MinAgeMonths       *int              `json:"min_age_months"`
	MinKg              *float64          `json:"min_kg"`
	MinMonths          *int              `json:"min_months"`
	Name               *string           `json:"name"`
	Names              map[string]string `json:"names"`
	ObservedMaxCm      *float64          `json:"observed_max_cm"`
	ObservedMinCm      *float64          `json:"observed_min_cm"`
	P25Kg              *float64          `json:"p25_kg"`
	P75Kg              *float64          `json:"p75_kg"`
	Population         *string           `json:"population"`
	SampleSize         *int              `json:"sample_size"`
	Scheme             *string           `json:"scheme"`
	SdCm               *float64          `json:"sd_cm"`
	SdKg               *float64          `json:"sd_kg"`
	Sex                *string           `json:"sex"`
	YearsAtBirth       *float64          `json:"years_at_birth"`
}
