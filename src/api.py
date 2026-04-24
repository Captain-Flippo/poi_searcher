from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from geocoding import geocode_address
from pois import POIFinder

app = FastAPI()

class AddressRequest(BaseModel):
    address: str

class POIResponse(BaseModel):
    name: str
    distance: float

@app.post("/search_pois", response_model=list[POIResponse])
async def search_pois(request: AddressRequest):
    try:
        coordinates = geocode_address(request.address)
        poi_finder = POIFinder()
        nearby_pois = poi_finder.find_nearby_pois(coordinates)
        return [{"name": poi.name, "distance": poi.distance} for poi in nearby_pois]
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))