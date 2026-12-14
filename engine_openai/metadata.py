"""Identity constants. Standard library only.

The TUI imports this module, not ``engine.py``, so reading the provider's
display name never pulls in the provider's SDK.
"""

PROVIDER_NAME = "OpenAI"
PROVIDER_HOMEPAGE = "https://openai.com"
PLATFORM = "openai"
API_KEY_ENV_VAR = "OPENAI_API_KEY"
API_KEY_PATTERN = r".+"
# Where OpenAI can be reached and paid for: "global" or "china".
SERVICE_REGIONS = ("global",)
# Countries and regions missing from OpenAI's supported-countries page (sovereign states plus Hong Kong and Macao).
REFUSED_COUNTRIES = ("BY", "CN", "CU", "HK", "IR", "KP", "MO", "RU", "SY", "VE")
