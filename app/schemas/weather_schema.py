from pydantic import BaseModel


class WeatherResponse(BaseModel):
    city: str
    temperature: float
    humidity: int
    condition: str
    wind_speed: float
    pressure: int

    risk_level: str
    travel_advice: str
    health_advice: str
    business_impact: str
    summary: str