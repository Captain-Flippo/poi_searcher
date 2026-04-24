# Architecture of the POI Finder Application

## Overview
The POI Finder application is designed to search for Points of Interest (POIs) near a given address and calculate the distance to these POIs using open-source APIs, primarily leveraging OpenStreetMap. The application is built using the `uv` framework, which allows for asynchronous handling of requests and efficient performance.

## Components

### 1. Application Entry Point (`src/app.py`)
This file serves as the main entry point for the application. It initializes the Uvicorn server and sets up the application logic, including routing and middleware. The app is structured to handle incoming requests and direct them to the appropriate API endpoints.

### 2. API Definition (`src/api.py`)
The API module defines the endpoints for the application. It includes functions that handle requests for searching POIs based on a provided address. The API is designed to return the distance to these POIs in kilometers, ensuring that users receive relevant information in a user-friendly format.

### 3. Geocoding Functionality (`src/geocoding.py`)
This module is responsible for converting addresses into geographic coordinates using OpenStreetMap or other open-source geocoding APIs. The `geocode_address` function takes an address string and returns its latitude and longitude, which are essential for locating nearby POIs.

### 4. POI Management (`src/pois.py`)
The POI Finder class encapsulates the logic for retrieving and processing Points of Interest. It includes methods like `find_nearby_pois`, which takes geographic coordinates and returns a list of nearby POIs. This module interacts with the geocoding functionality to provide accurate results based on user input.

### 5. Utility Functions (`src/utils.py`)
Utility functions assist with various tasks throughout the application, such as calculating distances between geographic coordinates and formatting data for output. This module helps maintain clean and reusable code.

### 6. Configuration Settings (`src/config.py`)
The configuration module contains settings for the application, including API keys and endpoint URLs. By exporting constants, this module ensures that sensitive information is managed in a centralized manner, making it easier to update and maintain.

## Testing
The application includes a comprehensive testing suite located in the `tests` directory. It consists of:

- `test_geocoding.py`: Unit tests for the geocoding functionality, ensuring that the `geocode_address` function returns accurate coordinates.
- `test_pois.py`: Unit tests for the POI functionality, validating the behavior of the `POIFinder` class and its methods.

## Conclusion
The architecture of the POI Finder application is designed to be modular and maintainable, allowing for easy updates and enhancements. Each component interacts seamlessly to provide users with accurate and efficient search results for Points of Interest based on their location.