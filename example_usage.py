from config import INSTAGRAM_USERNAME, INSTAGRAM_PASSWORD, MIN_REQUEST_DELAY
from api_client import SafeInstagramClient

def main():
    try:
        print("Attempting to login...")
        client = SafeInstagramClient(
            username=INSTAGRAM_USERNAME,
            password=INSTAGRAM_PASSWORD,
            min_delay=MIN_REQUEST_DELAY
        )
        
        print("\nFetching complete lists...")
        followers = client.get_all_followers(max_count=5000)
        print(f"Found {len(followers)} followers")
        
        following = client.get_all_following(max_count=5000)
        print(f"Found {len(following)} following")
        
        # Analyze the lists
        client.analyze_follow_lists(followers, following)
        
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    main()
