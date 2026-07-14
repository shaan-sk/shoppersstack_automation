"""Central configuration for the framework."""


class Config:
    BASE_URL = "https://www.shoppersstack.com/"

    # Timeouts (seconds)
    IMPLICIT_WAIT = 0          # keep 0 — we use explicit waits everywhere
    EXPLICIT_WAIT = 20
    PAGE_LOAD_TIMEOUT = 45

    # Defaults
    DEFAULT_BROWSER = "chrome"
    HEADLESS = False

    # Demo credentials — replace with your own or set via env vars
    TEST_EMAIL = "beginner_demo_user@example.com"
    TEST_PASSWORD = "Password@123"

    # Sample product to search for during E2E
    SEARCH_KEYWORD = "shoes"
