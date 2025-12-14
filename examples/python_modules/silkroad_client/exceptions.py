"""
Excepții pentru clientul Silkroad API.
"""


class SilkroadAPIError(Exception):
    """Eroare generală de API."""
    pass


class AuthenticationError(SilkroadAPIError):
    """Eroare de autentificare."""
    pass


class NotFoundError(SilkroadAPIError):
    """Resursă negăsită."""
    pass


class ServerError(SilkroadAPIError):
    """Eroare de server."""
    pass
