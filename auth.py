from pathlib import Path
from instagrapi import Client
from instagrapi.exceptions import LoginRequired

class InstagramAuth:
    def __init__(self, username=None):
        self.client = Client()
        self.username = username
        
        # Use absolute path for session file based on username
        if username:
            session_file = f"session_{username}.json"
        else:
            session_file = "session.json"
        
        self.session_file = Path(session_file).resolve()
        
        # Set custom device settings
        self.client.set_device({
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
    
    def load_session(self):
        """Load existing session"""
        if self.session_file.exists():
            try:
                self.client.load_settings(str(self.session_file))
                self.client.get_timeline_feed()
                print("Successfully loaded existing session!")
                return True
            except Exception as e:
                print(f"Session invalid, creating new login: {e}")
        return False
    
    def save_session(self):
        """Save current session"""
        try:
            self.client.dump_settings(str(self.session_file))
            print("Successfully saved session!")
        except Exception as e:
            print(f"Failed to save session: {e}")
    
    def login_to_instagram(self, username, password):
        """Login to Instagram"""
        try:
            # Try to load existing session first
            if self.load_session():
                return True
            
            # Regular login if no session exists or session is invalid
            self.client.login(username, password)
            self.save_session()
            print("Successfully logged in and saved session!")
            return True
            
        except Exception as e:
            print(f"Login failed: {e}")
            return False
    
    def is_authenticated(self):
        """Check if client is authenticated"""
        try:
            self.client.account_info()
            return True
        except LoginRequired:
            return False
