
import math
from typing import Optional, Tuple

from smolagents import tool


@tool
def calculate_passenger_flight_time(
    origin_coords: Tuple[float, float],
    destination_coords: Tuple[float, float],
    cruising_speed_kmh: Optional[float] = 850.0,
) -> float:
    """
    Estimate passenger aircraft travel time between two locations.

    Uses the Haversine formula to calculate great-circle distance.

    Args:
        origin_coords: (latitude, longitude)
        destination_coords: (latitude, longitude)
        cruising_speed_kmh: Aircraft cruising speed in km/h.

    Returns:
        Estimated travel time in hours.
    """

    EARTH_RADIUS_KM = 6371.0
    ROUTE_FACTOR = 1.10
    TAKEOFF_LANDING_HOURS = 0.5

    # Validate coordinates
    for coords in (origin_coords, destination_coords):
        if len(coords) != 2:
            raise ValueError("Coordinates must contain latitude and longitude.")

        lat, lon = coords

        if not (-90 <= lat <= 90):
            raise ValueError("Latitude must be between -90 and 90.")

        if not (-180 <= lon <= 180):
            raise ValueError("Longitude must be between -180 and 180.")

    # Validate speed
    if cruising_speed_kmh is None:
        cruising_speed_kmh = 850.0

    if not math.isfinite(cruising_speed_kmh) or cruising_speed_kmh <= 0:
        raise ValueError("Cruising speed must be a positive finite number.")

    # Convert coordinates to radians
    lat1, lon1 = map(math.radians, origin_coords)
    lat2, lon2 = map(math.radians, destination_coords)

    # Haversine calculation
    dlat = lat2 - lat1
    dlon = lon2 - lon1

    a = (
        math.sin(dlat / 2) ** 2
        + math.cos(lat1)
        * math.cos(lat2)
        * math.sin(dlon / 2) ** 2
    )

    a = min(1.0, max(0.0, a))

    c = 2 * math.atan2(
        math.sqrt(a),
        math.sqrt(1 - a)
    )

    # Calculate distance
    distance = EARTH_RADIUS_KM * c

    # Account for indirect routes
    adjusted_distance = distance * ROUTE_FACTOR

    # Calculate estimated flight time
    flight_time = (
        adjusted_distance / cruising_speed_kmh
    ) + TAKEOFF_LANDING_HOURS

    return round(flight_time, 2)
