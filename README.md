# POI Finder

## Overview
POI Finder is a Python application that allows users to search for Points of Interest (POIs) near a given address. Utilizing OpenStreetMap and other open-source APIs, the application provides users with the distance in kilometers to these POIs.

## Features
- Geocoding of addresses to geographic coordinates.
- Searching for nearby Points of Interest based on user-provided addresses.
- Calculation of distances to the identified POIs.

## Project Structure
```
poi-finder/
├── src/                  # Source code for the application
│   ├── app.py           # Entry point of the application
│   ├── api.py           # API endpoints for searching POIs
│   ├── geocoding.py     # Geocoding functionality
│   ├── pois.py          # Logic for managing POIs
│   ├── utils.py         # Utility functions
│   ├── config.py        # Configuration settings
│   └── __init__.py      # Package initialization
├── tests/                # Unit tests for the application
│   ├── test_geocoding.py # Tests for geocoding functionality
│   ├── test_pois.py      # Tests for POI functionality
│   └── __init__.py       # Package initialization
├── docs/                 # Documentation
│   └── architecture.md    # Architecture documentation
├── .gitignore            # Files to ignore in version control
├── pyproject.toml        # Project configuration
├── requirements.txt      # Required Python packages
└── README.md             # Project documentation
```

## Installation
1. Clone the repository:
   ```
   git clone https://github.com/yourusername/poi-finder.git
   ```
2. Navigate to the project directory:
   ```
   cd poi-finder
   ```
3. Install the required packages using uv:
   ```
   # install uv if you don't have it
   pip install uv

   # install project dependencies via uv
   uv install
   ```

## Usage
To run the application, execute the following command:
```
uvicorn src/app:app --reload
```
You can then access the API at `http://127.0.0.1:8000`.

## Contributing
Contributions are welcome! Please open an issue or submit a pull request for any enhancements or bug fixes.

## License
This project is licensed under the MIT License. See the LICENSE file for details.