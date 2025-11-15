# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import TypedDict

__all__ = ["LocationParam"]


class LocationParam(TypedDict, total=False):
    """Geographic location information for task runs.

    Location tags can be used to provide context about the geographic location
    associated with a task run. This can help with location-specific processing,
    filtering, or routing.
    """

    latitude: float
    """Latitude coordinate in decimal degrees.

    Must be between -90.0 and 90.0.
    """

    longitude: float
    """Longitude coordinate in decimal degrees.

    Must be between -180.0 and 180.0.
    """

    country_code: str
    """ISO 3166-1 alpha-2 country code (e.g., "US", "GB", "FR").

    Must be exactly 2 characters.
    """

    region: str
    """State, province, or region name (e.g., "California", "Ontario").

    Maximum length: 100 characters.
    """

    city: str
    """City name (e.g., "San Francisco", "London").

    Maximum length: 100 characters.
    """

    timezone: str
    """IANA timezone identifier (e.g., "America/Los_Angeles", "Europe/London").

    Maximum length: 50 characters.
    """

    address: str
    """Full address string (e.g., "1600 Amphitheatre Parkway, Mountain View, CA 94043").

    Maximum length: 500 characters.
    """

    postal_code: str
    """Postal or ZIP code.

    Maximum length: 20 characters.
    """

