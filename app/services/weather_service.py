import requests


def get_rain_prediction(forecasts):

    rain_count = 0
    next_rain_time = None

    for item in forecasts[:8]:  # Next 24 hours

        weather_desc = item["weather"][0]["description"]

        if "rain" in weather_desc.lower():

            rain_count += 1

            if next_rain_time is None:
                next_rain_time = item["dt_txt"]

    if rain_count > 0:

        return {
            "will_rain": True,
            "chance": f"{rain_count * 12}%",
            "next_possible_rain": next_rain_time
        }

    return {
        "will_rain": False,
        "chance": "20%",
        "next_possible_rain": "No rain expected in next 24 hours"
    }


def get_weather(city, api_key):

    url = (
        "https://api.openweathermap.org/data/2.5/forecast"
        f"?q={city}&appid={api_key}&units=metric"
    )

    response = requests.get(url)
    data = response.json()

    if "list" not in data:
        raise Exception(data.get("message"))

    forecasts = data["list"]

    forecast = forecasts[0]

    rain_prediction = get_rain_prediction(forecasts)

    return {
        "city": city,
        "temperature": forecast["main"]["temp"],
        "humidity": forecast["main"]["humidity"],
        "condition": forecast["weather"][0]["description"],
        "wind_speed": forecast["wind"]["speed"],
        "pressure": forecast["main"]["pressure"],
        "rain_prediction": rain_prediction
    }