import pytest
from src.pois import POIFinder

def test_find_nearby_pois():
    poi_finder = POIFinder()
    # Example coordinates for testing
    latitude = 40.7128
    longitude = -74.0060
    pois = poi_finder.find_nearby_pois(latitude, longitude)
    
    # Check that the returned POIs are a list
    assert isinstance(pois, list)
    
    # Check that the list is not empty (assuming there are known POIs in the area)
    assert len(pois) > 0

    # Check that each POI has the expected structure (example structure)
    for poi in pois:
        assert 'name' in poi
        assert 'distance' in poi
        assert isinstance(poi['distance'], (int, float))  # Distance should be a number

def test_find_nearby_pois_no_results():
    poi_finder = POIFinder()
    # Coordinates that are unlikely to have POIs
    latitude = -90.0
    longitude = 0.0
    pois = poi_finder.find_nearby_pois(latitude, longitude)
    
    # Check that the returned POIs list is empty
    assert pois == []