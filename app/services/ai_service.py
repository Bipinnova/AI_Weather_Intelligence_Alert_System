import json
import google.generativeai as genai


def analyze_weather(weather, gemini_api_key):

    genai.configure(api_key=gemini_api_key)

    model = genai.GenerativeModel("gemini-2.5-flash")

    prompt = f"""
    You are a professional weather intelligence analyst.

    Weather Data:

    {weather}

    Provide JSON only.

    Fields:

    risk_level
    travel_advice
    health_advice
    business_impact
    summary

    Keep responses under 30 words each.
    No markdown.
    No explanations.
    """

#     prompt = f"""
# You are an expert weather intelligence system.

# Weather Data:

# City: {weather['city']}
# Temperature: {weather['temperature']}
# Humidity: {weather['humidity']}
# Pressure: {weather['pressure']}
# Condition: {weather['condition']}
# Wind Speed: {weather['wind_speed']}

# IMPORTANT:

# 1. Use ONLY supplied weather data.
# 2. Do NOT assume floods, disasters or storms.
# 3. Keep advice concise.
# 4. Return valid JSON only.

# Output format:

# {{
#     "risk_level": "",
#     "travel_advice": "",
#     "health_advice": "",
#     "business_impact": "",
#     "summary": ""
# }}
#"""

    response = model.generate_content(prompt)

    text = response.text.strip()

    if text.startswith("```json"):
        text = text.replace("```json", "").replace("```", "").strip()

    return json.loads(text)