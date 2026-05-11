def analyze(data):

    temp = data["temperature"]
    humidity = data["humidity"]
    soil = data["soil_moisture"]
    light = data["light"]

    alerts = []
    suggestions = []

    # 🌡️ Temperature logic (greenhouse heat control)
    if temp > 35:
        alerts.append("Critical Heat Level")
        suggestions.append("Turn ON ventilation fans immediately")

    elif temp < 18:
        alerts.append("Low Temperature")
        suggestions.append("Activate heating system")

    # 💧 Humidity logic (fungus control)
    if humidity > 80:
        alerts.append("High Humidity Risk")
        suggestions.append("Risk of fungal disease → reduce humidity")

    # 🌱 Soil logic (irrigation but smart)
    if soil < 30:
        alerts.append("Dry Soil Detected")
        suggestions.append("Start drip irrigation cycle")

    # ☀️ Light logic (photosynthesis)
    if light < 300:
        suggestions.append("Low light → turn ON grow lights")

    return {
        "alerts": alerts,
        "suggestions": suggestions
    }