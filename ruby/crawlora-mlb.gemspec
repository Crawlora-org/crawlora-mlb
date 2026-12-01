require_relative "lib/crawlora/mlb/version"

Gem::Specification.new do |spec|
  spec.name = "crawlora-mlb"
  spec.version = Crawlora::Mlb::VERSION
  spec.summary = "MLB API client for Crawlora (66 endpoints)"
  spec.description = "Ruby client for Crawlora's hosted MLB API. Access game schedules and details, box scores, standings, player and team statistics, news, and league discovery. Requires a Crawlora API key."
  spec.authors = ["Crawlora"]
  spec.license = "MIT"
  spec.required_ruby_version = ">= 2.6"
  spec.files = Dir["lib/**/*.rb", "README.md", "CHANGELOG.md", "LICENSE"]
  spec.require_paths = ["lib"]
  spec.homepage = "https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=mlb-ruby-homepage"
  spec.metadata = { "source_code_uri" => "https://github.com/Crawlora-org/crawlora-mlb", "documentation_uri" => "https://github.com/Crawlora-org/crawlora-mlb/blob/main/ruby/README.md", "rubygems_mfa_required" => "true" }

end
