# import os
# print(os.getenv("farmer assistant api"))

# import streamlit as st
# import requests

import streamlit as st
import requests

API_KEY = "eb5f8756240c09daa81cfa6d232f966e"

def get_weather(city):
    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
    response = requests.get(url)
    data = response.json()

    if data.get("cod") == 200:
        return {
            "city": data["name"],
            "temp": data["main"]["temp"],
            "humidity": data["main"]["humidity"],
            "weather": data["weather"][0]["description"]
        }
    return None

st.title("🌦️ Weather App")

# 👉 ONLY ONE input
city = st.text_input("Enter city name", key="city_input")

if st.button("Submit"):
    if city:
        weather = get_weather(city)

        if weather:
            st.sidebar.header("🌍 Weather Details")
            st.sidebar.write(f"📍 City: {weather['city']}")
            st.sidebar.write(f"🌡️ Temp: {weather['temp']} °C")
            st.sidebar.write(f"💧 Humidity: {weather['humidity']}%")
            st.sidebar.write(f"🌥️ Condition: {weather['weather']}")

            st.success("✅ Weather fetched successfully")
        else:
            st.error("❌ City not found")
    else:
        st.warning("⚠️ Enter city name")



#