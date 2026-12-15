require_relative "lib/crawlora/openf1/version"

Gem::Specification.new do |spec|
  spec.name = "crawlora-openf1"
  spec.version = Crawlora::Openf1::VERSION
  spec.summary = "OpenF1 API client for Crawlora (18 endpoints)"
  spec.description = "Ruby client for Crawlora's hosted OpenF1 API. Access Formula 1 meetings, session results, lap data, telemetry, positions, and team radio. Requires a Crawlora API key."
  spec.authors = ["Crawlora"]
  spec.license = "MIT"
  spec.required_ruby_version = ">= 2.6"
  spec.files = Dir["lib/**/*.rb", "README.md", "CHANGELOG.md", "LICENSE"]
  spec.require_paths = ["lib"]
  spec.homepage = "https://crawlora.net/?utm_source=rubygems&utm_medium=referral&utm_campaign=platform-clients&utm_content=openf1-ruby-homepage"
  spec.metadata = { "source_code_uri" => "https://github.com/Crawlora-org/crawlora-openf1", "documentation_uri" => "https://github.com/Crawlora-org/crawlora-openf1/blob/main/ruby/README.md", "rubygems_mfa_required" => "true" }

end
