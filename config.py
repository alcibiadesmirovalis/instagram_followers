import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Instagram credentials
INSTAGRAM_USERNAME = os.getenv("INSTAGRAM_USERNAME")
INSTAGRAM_PASSWORD = os.getenv("INSTAGRAM_PASSWORD")

# Validate credentials are loaded
if not INSTAGRAM_USERNAME or not INSTAGRAM_PASSWORD:
    raise ValueError("INSTAGRAM_USERNAME and INSTAGRAM_PASSWORD must be set in .env file")

# Proxy settings (optional)
PROXY_URL = os.getenv("PROXY_URL", None)  # Format: http://ip:port or https://ip:port

# API settings
MIN_REQUEST_DELAY = int(os.getenv("MIN_REQUEST_DELAY", "2"))  # Seconds between requests
SESSION_FILE = os.getenv("SESSION_FILE", "session.json")

# User agents to rotate (optional)
USER_AGENTS = [
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36",
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36",
    "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36",
]
