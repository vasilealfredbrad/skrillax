"""
Client Python pentru API-ul Silkroad Server.
"""

import requests
from typing import Optional, Dict, Any
from .exceptions import SilkroadAPIError, AuthenticationError, NotFoundError


class SilkroadClient:
    """Client pentru interacțiunea cu API-ul Silkroad Server."""
    
    def __init__(self, base_url: str, auth_token: Optional[str] = None):
        """
        Inițializează clientul.
        
        Args:
            base_url: URL-ul de bază al serverului (ex: "http://localhost:15780")
            auth_token: Token-ul de autentificare (opțional)
        """
        self.base_url = base_url.rstrip('/')
        self.auth_token = auth_token
        self.session = requests.Session()
        
        if auth_token:
            self.session.headers.update({'TOKEN': auth_token})
    
    def _request(self, method: str, endpoint: str, **kwargs) -> Dict[Any, Any]:
        """
        Efectuează un request HTTP.
        
        Args:
            method: Metoda HTTP (GET, POST, etc.)
            endpoint: Endpoint-ul API
            **kwargs: Argumente suplimentare pentru requests
            
        Returns:
            Răspunsul JSON
            
        Raises:
            SilkroadAPIError: Dacă request-ul eșuează
        """
        url = f"{self.base_url}{endpoint}"
        
        try:
            response = self.session.request(method, url, **kwargs)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.HTTPError as e:
            if response.status_code == 401:
                raise AuthenticationError("Invalid authentication token")
            elif response.status_code == 404:
                raise NotFoundError(f"Resource not found: {endpoint}")
            else:
                raise SilkroadAPIError(f"HTTP error: {e}")
        except requests.exceptions.RequestException as e:
            raise SilkroadAPIError(f"Request failed: {e}")
    
    def get_server_status(self) -> Dict[str, Any]:
        """
        Obține statusul serverului.
        
        Returns:
            Dict cu statusul serverului (healthy, population)
        """
        return self._request('GET', '/status')
    
    def request_spot(self, user_id: int, username: str) -> Dict[str, Any]:
        """
        Solicită un loc pentru un utilizator.
        
        Args:
            user_id: ID-ul utilizatorului
            username: Numele utilizatorului
            
        Returns:
            Dict cu răspunsul (token, alive, etc.)
        """
        data = {
            'user_id': user_id,
            'username': username
        }
        return self._request('POST', '/request', json=data)
    
    # Poți adăuga aici metode noi pentru endpoint-uri noi pe care le creezi
    # Exemplu:
    # def get_player_stats(self, player_id: int) -> Dict[str, Any]:
    #     return self._request('GET', f'/api/player/{player_id}/stats')
