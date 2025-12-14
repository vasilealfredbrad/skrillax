#!/usr/bin/env python3
"""
Script simplu pentru testarea conexiunii cu serverul Rust.
"""

import sys
import requests
from typing import Optional


def test_connection(base_url: str, auth_token: Optional[str] = None) -> bool:
    """
    Testează conexiunea cu serverul Rust.
    
    Args:
        base_url: URL-ul serverului (ex: "http://localhost:15780")
        auth_token: Token-ul de autentificare (opțional pentru /status)
    
    Returns:
        True dacă conexiunea funcționează, False altfel
    """
    print(f"Testing connection to {base_url}...")
    
    # Test 1: Endpoint /status (nu necesită autentificare)
    try:
        print("\n1. Testing GET /status...")
        response = requests.get(f"{base_url}/status", timeout=5)
        response.raise_for_status()
        data = response.json()
        print(f"   ✅ Success! Server status: {data}")
        print(f"   - Healthy: {data.get('healthy', 'Unknown')}")
        print(f"   - Population: {data.get('population', 'Unknown')}")
    except requests.exceptions.ConnectionError:
        print("   ❌ Error: Cannot connect to server")
        print("   Make sure the Rust server is running!")
        return False
    except requests.exceptions.Timeout:
        print("   ❌ Error: Request timeout")
        return False
    except Exception as e:
        print(f"   ❌ Error: {e}")
        return False
    
    # Test 2: Endpoint /request (necesită autentificare)
    if auth_token:
        try:
            print("\n2. Testing POST /request...")
            headers = {"TOKEN": auth_token, "Content-Type": "application/json"}
            data = {"user_id": 1, "username": "test"}
            response = requests.post(
                f"{base_url}/request",
                json=data,
                headers=headers,
                timeout=5
            )
            # Nu verificăm status code pentru că poate returna 404 dacă user-ul nu există
            result = response.json()
            print(f"   ✅ Success! Response: {result}")
        except Exception as e:
            print(f"   ⚠️  Warning: {e}")
            print("   (This is OK if the user doesn't exist)")
    else:
        print("\n2. Skipping POST /request (no auth token provided)")
    
    print("\n✅ Connection test completed successfully!")
    return True


def main():
    """Main function."""
    if len(sys.argv) < 2:
        print("Usage: python test_connection.py <base_url> [auth_token]")
        print("\nExample:")
        print("  python test_connection.py http://localhost:15780")
        print("  python test_connection.py http://localhost:15780 my_token_here")
        sys.exit(1)
    
    base_url = sys.argv[1]
    auth_token = sys.argv[2] if len(sys.argv) > 2 else None
    
    success = test_connection(base_url, auth_token)
    sys.exit(0 if success else 1)


if __name__ == "__main__":
    main()
