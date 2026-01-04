import time
from typing import Optional, List, Dict
from auth import InstagramAuth

class SafeInstagramClient:
    def __init__(self, username, password, min_delay=2):
        """
        Initialize Instagram client
        
        Args:
            username: Instagram username
            password: Instagram password
            min_delay: Minimum delay between requests in seconds (default: 2)
        """
        self.auth = InstagramAuth(username=username)
        self.min_delay = min_delay
        self.last_request_time = 0
        
        if not self.auth.login_to_instagram(username, password):
            raise Exception("Failed to authenticate with Instagram")
    
    def _apply_delay(self):
        """Apply delay between requests"""
        elapsed = time.time() - self.last_request_time
        if elapsed < self.min_delay:
            time.sleep(self.min_delay - elapsed)
        self.last_request_time = time.time()
    
    def get_user_info(self, username: str) -> Optional[Dict]:
        """Get user information"""
        self._apply_delay()
        try:
            user = self.auth.client.user_info_by_username(username)
            return user.dict()
        except Exception as e:
            print(f"Error getting user info for {username}: {e}")
            return None
    
    def get_user_posts(self, username: str, amount: int = 10) -> List[Dict]:
        """Get user's recent posts"""
        self._apply_delay()
        try:
            posts = self.auth.client.user_medias(
                self.auth.client.user_id_from_username(username),
                amount=amount
            )
            return [post.dict() for post in posts]
        except Exception as e:
            print(f"Error getting posts for {username}: {e}")
            return []
    
    def get_post_comments(self, media_id: int) -> List[Dict]:
        """Get comments on a specific post"""
        self._apply_delay()
        try:
            comments = self.auth.client.media_comments(media_id)
            return [comment.dict() for comment in comments]
        except Exception as e:
            print(f"Error getting comments for media {media_id}: {e}")
            return []
    
    def get_followers(self, username: str) -> List[Dict]:
        """Get followers list"""
        self._apply_delay()
        try:
            user_id = self.auth.client.user_id_from_username(username)
            followers = self.auth.client.user_followers(user_id)
            return [follower.dict() for follower in followers]
        except Exception as e:
            print(f"Error getting followers for {username}: {e}")
            return []
    
    def get_following(self, username: str) -> List[Dict]:
        """Get following list"""
        self._apply_delay()
        try:
            user_id = self.auth.client.user_id_from_username(username)
            following = self.auth.client.user_following(user_id)
            return [follow.dict() for follow in following]
        except Exception as e:
            print(f"Error getting following for {username}: {e}")
            return []
    
    def get_account_info(self) -> Optional[Dict]:
        """Get authenticated account info"""
        self._apply_delay()
        try:
            user_id = self.auth.client.user_id
            user_data = self.auth.client.private_request(f"users/{user_id}/info")
            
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
            return None
        except Exception as e:
            print(f"Error getting account info: {e}")
            return None
    
    def get_recent_posts(self, count: int = 5) -> List[Dict]:
        """Get recent posts"""
        self._apply_delay()
        try:
            feed_items = self.auth.client.private_request("feed/user/" + str(self.auth.client.user_id))
            
            if 'items' in feed_items:
                posts = []
                for item in feed_items['items'][:count]:
                    post_info = {
                        'id': item.get('id'),
                        'type': item.get('media_type'),
                        'caption': item.get('caption', {}).get('text', '') if item.get('caption') else '',
                        'likes': item.get('like_count', 0),
                        'comments': item.get('comment_count', 0),
                        'image_url': item.get('image_versions2', {}).get('candidates', [{}])[0].get('url', '')
                    }
                    posts.append(post_info)
                return posts
            return []
        except Exception as e:
            print(f"Error getting recent posts: {e}")
            return []
    
    def get_all_followers(self, max_count: int = 5000) -> List[Dict]:
        """Get all followers"""
        all_followers = []
        next_max_id = None
        
        while len(all_followers) < max_count:
            self._apply_delay()
            try:
                params = {"count": 100}
                if next_max_id:
                    params["max_id"] = next_max_id
                
                result = self.auth.client.private_request(
                    f"friendships/{self.auth.client.user_id}/followers/",
                    params=params
                )
                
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
    
    def get_all_following(self, max_count: int = 5000) -> List[Dict]:
        """Get all following"""
        all_following = []
        next_max_id = None
        
        while len(all_following) < max_count:
            self._apply_delay()
            try:
                params = {"count": 100}
                if next_max_id:
                    params["max_id"] = next_max_id
                
                result = self.auth.client.private_request(
                    f"friendships/{self.auth.client.user_id}/following/",
                    params=params
                )
                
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
    
    def analyze_follow_lists(self, followers: List[Dict], following: List[Dict]) -> Dict:
        """Analyze followers and following lists"""
        following_set = set(user['username'] for user in following)
        followers_set = set(user['username'] for user in followers)
        
        not_following_back = following_set - followers_set
        you_dont_follow_back = followers_set - following_set
        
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
        from pathlib import Path
        project_dir = Path(__file__).parent
        
        with open(project_dir / 'non_followers.txt', 'w') as f:
            f.write('\n'.join(sorted(not_following_back)))
        
        with open(project_dir / 'not_following_back.txt', 'w') as f:
            f.write('\n'.join(sorted(you_dont_follow_back)))
        
        return {
            'total_followers': len(followers_set),
            'total_following': len(following_set),
            'not_following_back': list(not_following_back),
            'you_dont_follow_back': list(you_dont_follow_back)
        }
