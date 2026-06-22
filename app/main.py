from fastapi import FastAPI, HTTPException

from app.config import (
    OPENWEATHER_API_KEY,
    GEMINI_API_KEY
)

from app.services.weather_service import (
    get_weather
)

from app.services.ai_service import (
    analyze_weather
)

from app.services.report_service import (
    save_report
)

app = FastAPI(
    title="AI Weather Intelligence & Alert Automation System"
)


@app.get("/", include_in_schema=False)
def home():
    return {
        "message":
        "AI Weather Intelligence API Running"
    }


@app.get("/weather-analysis/{city}")
def weather_analysis(city: str):

    try:

        weather = get_weather(
            city,
            OPENWEATHER_API_KEY
        )

        analysis = analyze_weather(
            weather,
            GEMINI_API_KEY
        )

        save_report(
            weather,
            analysis
        )

        return {

    "city": weather["city"],

    "temperature": {
        "icon": "🌡️",
        "value": f"{weather['temperature']}°C"
    },

    "humidity": {
        "icon": "💧",
        "value": f"{weather['humidity']}%"
    },

    "condition": {
        "icon": "☁️",
        "value": weather["condition"]
    },

    "wind_speed": {
        "icon": "🌬️",
        "value": f"{weather['wind_speed']} m/s"
    },

    "pressure": {
        "icon": "📊",
        "value": f"{weather['pressure']} hPa"
    },

    "rain_prediction": weather["rain_prediction"],

    **analysis
}

    except Exception as e:

        raise HTTPException(
            status_code=400,
            detail=str(e)
        )
