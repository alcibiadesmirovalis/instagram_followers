import requests
from typing import Optional, List

class ProxyHelper:
    """Helper class to manage and test proxies"""
    
    PROXY_LISTS = {
        'free': [
            'http://proxy1.example.com:8080',
            'http://proxy2.example.com:8080',
        ]
    }
    
    @staticmethod
    def test_proxy(proxy_url: str, timeout: int = 5) -> bool:
        """Test if a proxy is working"""
        try:
            response = requests.get(
                'https://www.instagram.com',
                proxies={'https': proxy_url},
                timeout=timeout
            )
            return response.status_code < 500
        except Exception as e:
            print(f"Proxy test failed: {e}")
            return False
    
    @staticmethod
    def get_working_proxy(proxy_list: List[str]) -> Optional[str]:
        """Find first working proxy from list"""
        for proxy in proxy_list:
            print(f"Testing proxy: {proxy}...", end=" ")
            if ProxyHelper.test_proxy(proxy):
                print("✓")
                return proxy
            print("✗")
        return None
    
    @staticmethod
    def format_proxy(ip: str, port: int, protocol: str = 'http') -> str:
        """Format proxy URL"""
        return f"{protocol}://{ip}:{port}"
    
    @staticmethod
    def format_proxy_with_auth(ip: str, port: int, username: str, password: str, protocol: str = 'http') -> str:
        """Format proxy URL with authentication"""
        return f"{protocol}://{username}:{password}@{ip}:{port}"

if __name__ == "__main__":
    print("Proxy Helper Utility")
    print("\nUsage:")
    print("1. Get a proxy from a free/paid proxy service")
    print("2. Add it to .env as PROXY_URL")
    print("3. Format: http://ip:port or http://username:password@ip:port")
    print("\nExample .env:")
    print("PROXY_URL=http://192.168.1.100:8080")
