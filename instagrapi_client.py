from instagrapi import Client
import json
import os

def login_to_instagram(username, password):
    try:
        # Create client instance
        cl = Client()
        
        # Set custom user agent and device settings
        cl.set_device({
            "app_version": "269.0.0.18.75",
            "android_version": "28",
            "android_release": "9.0",
            "dpi": "640dpi",
            "resolution": "1440x2560",
            "manufacturer": "samsung",
            "device": "SM-G965F",
            "model": "star2qltecs",
            "cpu": "samsungexynos9810",
            "version_code": "314665256"
        })
        
        # Set proxy if needed (optional, uncomment if you're getting blocked)
        # cl.set_proxy("socks5://127.0.0.1:9050")
        
        # Try to load existing session
        session_file = f"session_{username}.json"
        if os.path.exists(session_file):
            try:
                cl.load_settings(session_file)
                cl.get_timeline_feed()  # Test if session is valid
                print("Successfully loaded existing session!")
                return cl
            except Exception as e:
                print(f"Session invalid, creating new login: {e}")

        # Regular login if no session exists or session is invalid
        cl.login(username, password)
        
        # Save session for future use
        cl.dump_settings(session_file)
        print("Successfully logged in and saved session!")
        return cl

    except Exception as e:
        print(f"Login failed: {e}")
        return None

def get_account_info(cl):
    try:
        # Get basic account info using private API
        user_id = cl.user_id
        user_data = cl.private_request(f"users/{user_id}/info")
        
        if 'user' in user_data:
            info = user_data['user']
            print("\nAccount Info:")
            print(f"Username: {info.get('username')}")
            print(f"Full Name: {info.get('full_name')}")
            print(f"Followers: {info.get('follower_count')}")
            print(f"Following: {info.get('following_count')}")
            print(f"Media Count: {info.get('media_count')}")
            print(f"Biography: {info.get('biography', 'No bio')}")
            print(f"Is Private: {info.get('is_private')}")
            return info
        else:
            print("Could not fetch user data")
            return None
            
    except Exception as e:
        print(f"Error getting account info: {e}")
        return None

def get_recent_posts(cl, count=5):
    try:
        # Get user feed using timeline API
        feed_items = cl.private_request("feed/user/" + str(cl.user_id))
        
        if 'items' in feed_items:
            print("\nRecent Posts:")
            for item in feed_items['items'][:count]:
                print(f"\nPost ID: {item.get('id')}")
                print(f"Type: {item.get('media_type')}")
                if 'caption' in item and item['caption']:
                    print(f"Caption: {item['caption'].get('text', '')[:50]}...")
                print(f"Likes: {item.get('like_count', 0)}")
                print(f"Comments: {item.get('comment_count', 0)}")
                if 'image_versions2' in item:
                    print(f"Image URL: {item['image_versions2']['candidates'][0]['url']}")
        else:
            print("No posts found")
            
    except Exception as e:
        print(f"Error getting posts: {e}")

def get_all_followers(cl, max_count=1000):
    all_followers = []
    next_max_id = None
    
    while len(all_followers) < max_count:
        try:
            params = {"count": 100}  # Instagram's max per request
            if next_max_id:
                params["max_id"] = next_max_id
                
            result = cl.private_request(f"friendships/{cl.user_id}/followers/", params=params)
            
            if 'users' not in result:
                break
                
            all_followers.extend(result['users'])
            
            if 'next_max_id' not in result:
                break
                
            next_max_id = result['next_max_id']
            print(f"Fetched {len(all_followers)} followers...")
            
        except Exception as e:
            print(f"Error while fetching followers: {e}")
            break
    
    return all_followers

def get_all_following(cl, max_count=1000):
    all_following = []
    next_max_id = None
    
    while len(all_following) < max_count:
        try:
            params = {"count": 100}  # Instagram's max per request
            if next_max_id:
                params["max_id"] = next_max_id
                
            result = cl.private_request(f"friendships/{cl.user_id}/following/", params=params)
            
            if 'users' not in result:
                break
                
            all_following.extend(result['users'])
            
            if 'next_max_id' not in result:
                break
                
            next_max_id = result['next_max_id']
            print(f"Fetched {len(all_following)} following...")
            
        except Exception as e:
            print(f"Error while fetching following: {e}")
            break
    
    return all_following

def show_non_followers(followers, following):
    following_usernames = set(user['username'] for user in following)
    followers_usernames = set(user['username'] for user in followers)
    
    not_following_back = following_usernames - followers_usernames
    
    print(f"\nUsers not following you back ({len(not_following_back)}):")
    print(f"Total following: {len(following_usernames)}")
    print(f"Total followers: {len(followers_usernames)}")
    
    for username in sorted(not_following_back):
        print(f"- {username}")

def analyze_follow_lists(followers, following):
    # Convert to sets of usernames
    following_set = set(user['username'] for user in following)
    followers_set = set(user['username'] for user in followers)
    
    # Find users who don't follow back
    not_following_back = following_set - followers_set
    
    # Find users you don't follow back
    you_dont_follow_back = followers_set - following_set
    
    # Print analysis
    print("\n=== FOLLOWERS/FOLLOWING ANALYSIS ===")
    print(f"\nTotal followers: {len(followers_set)}")
    print(f"Total following: {len(following_set)}")
    
    print(f"\n1. Users who don't follow you back ({len(not_following_back)}):")
    for username in sorted(not_following_back):
        print(f"- {username}")
    
    print(f"\n2. Users you don't follow back ({len(you_dont_follow_back)}):")
    for username in sorted(you_dont_follow_back):
        print(f"- {username}")
    
    # Save results to files
    with open('non_followers.txt', 'w') as f:
        f.write('\n'.join(sorted(not_following_back)))
    
    with open('not_following_back.txt', 'w') as f:
        f.write('\n'.join(sorted(you_dont_follow_back)))

if __name__ == "__main__":
    USERNAME = ""
    PASSWORD = ""
    
    print("Attempting to login...")
    client = login_to_instagram(USERNAME, PASSWORD)
    
    if client:
        print("\nFetching complete lists...")
        # Get ALL followers and following (increased limit)
        followers = get_all_followers(client, max_count=5000)
        print(f"Found {len(followers)} followers")
        
        following = get_all_following(client, max_count=5000)
        print(f"Found {len(following)} following")
        
        # Analyze the lists
        analyze_follow_lists(followers, following)
