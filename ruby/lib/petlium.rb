require "net/http"
require "json"
require "uri"

module Petlium
  class ApiError < StandardError
    attr_reader :status, :retry_after

    def initialize(response)
      @status = response.code.to_i
      @retry_after = response["Retry-After"]
      super("Petlium HTTP #{@status}")
    end
  end

  class Client
    def initialize(key: ENV["PETLIUM_API_KEY"], base_url: ENV.fetch("PETLIUM_API_URL", "https://api.petlium.dev"))
      raise ArgumentError, "Invalid Petlium key" unless key.nil? || key.empty? || key.match?(/\A[!-~]+\z/)

      @key = key
      @url = URI(base_url)
      local = %w[localhost 127.0.0.1].include?(@url.host)
      unless @url.host && (@url.scheme == "https" || (local && @url.scheme == "http"))
        raise ArgumentError, "Use HTTPS or local development HTTP"
      end
    end

    def inspect
      "#<Petlium::Client>"
    end

    def list_species(**filters)
      get("species", filters)
    end

    def get_species(id, **filters)
      get("species/#{segment(id)}", filters)
    end

    def list_breeds(id, **filters)
      get("species/#{segment(id)}/breeds", filters)
    end

    def get_breed(id, **filters)
      get("breeds/#{segment(id)}", filters)
    end

    def list_taxa(**filters)
      get("taxa", filters)
    end

    def get_taxon(id, **filters)
      get("taxa/#{segment(id)}", filters)
    end

    def list_animal_colors(**filters)
      get("animal-colors", filters)
    end

    def list_animal_measurements(**filters)
      get("animal-measurements", filters)
    end

    def list_animal_sizes(**filters)
      get("animal-sizes", filters)
    end

    def list_life_expectancy(**filters)
      get("life-expectancy", filters)
    end

    def list_life_stages(**filters)
      get("life-stages", filters)
    end

    def list_coat_types(**filters)
      get("coat-types", filters)
    end

    def list_eye_colors(**filters)
      get("eye-colors", filters)
    end

    def list_distinctive_features(**filters)
      get("distinctive-features", filters)
    end

    def list_blood_groups(id, **filters)
      get("species/#{segment(id)}/blood-groups", filters)
    end

    private

    def segment(id)
      raise ArgumentError, "Invalid Petlium ID" unless id.match?(/\A[a-z][a-z0-9]{23}\z/)

      id
    end

    def get(path, filters)
      http = Net::HTTP.new(@url.hostname, @url.port, nil)
      http.use_ssl = @url.scheme == "https"
      http.open_timeout = http.read_timeout = 10
      http.max_retries = 0
      query = URI.encode_www_form(filters.compact)
      target = "/v1/#{path}"
      target += "?#{query}" unless query.empty?
      headers = @key.to_s.empty? ? {} : { "Authorization" => "Bearer #{@key}" }
      response = http.get(target, headers)
      raise ApiError.new(response) unless response.code == "200"

      JSON.parse(response.body)
    end
  end
end
