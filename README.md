# Instagram API Client

A simple Instagram API client using `instagrapi` for fetching followers, following, and analyzing follow relationships.

## Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Create `.env` file from `.env.example`:
```bash
cp .env.example .env
```

3. Add your Instagram credentials to `.env`:
```
INSTAGRAM_USERNAME=your_username
INSTAGRAM_PASSWORD=your_password
```

## Usage

Run the main script:
```bash
python3 example_usage.py
```

## Output

The script generates two files:
- `non_followers.txt` - Users who don't follow you back
- `not_following_back.txt` - Users you don't follow back

## Features

- Session persistence (reuses login session)
- Rate limiting between requests
- Fetches complete follower/following lists
- Analyzes follow relationships
- Saves results to text files

## Files

- `auth.py` - Instagram authentication
- `api_client.py` - Main API client
- `config.py` - Configuration loader
- `example_usage.py` - Example script
