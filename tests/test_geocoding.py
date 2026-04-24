import pytest
from src.geocoding import geocode_address

def test_geocode_address_valid():
    address = "1600 Amphitheatre Parkway, Mountain View, CA"
    expected_coordinates = (37.422, -122.084)  # Example coordinates
    result = geocode_address(address)
    assert result == expected_coordinates

def test_geocode_address_invalid():
    address = "This address does not exist"
    result = geocode_address(address)
    assert result is None  # Assuming the function returns None for invalid addresses

def test_geocode_address_empty():
    address = ""
    result = geocode_address(address)
    assert result is None  # Assuming the function returns None for empty addresses