class POIFinder:
    def __init__(self, api_client):
        self.api_client = api_client

    def find_nearby_pois(self, latitude, longitude, radius=5000):
        # Logic to retrieve nearby POIs using the API client
        pois = self.api_client.get_nearby_pois(latitude, longitude, radius)
        return pois

    def calculate_distance(self, poi_location, user_location):
        # Logic to calculate distance between two geographic points
        distance = self._haversine_distance(poi_location, user_location)
        return distance

    def _haversine_distance(self, point1, point2):
        # Implementation of the Haversine formula to calculate distance
        from math import radians, sin, cos, sqrt, atan2

        lat1, lon1 = radians(point1[0]), radians(point1[1])
        lat2, lon2 = radians(point2[0]), radians(point2[1])

        dlon = lon2 - lon1
        dlat = lat2 - lat1

        a = sin(dlat / 2)**2 + cos(lat1) * cos(lat2) * sin(dlon / 2)**2
        c = 2 * atan2(sqrt(a), sqrt(1 - a))

        # Radius of Earth in kilometers
        radius = 6371
        return radius * c