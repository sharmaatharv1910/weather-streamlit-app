import streamlit as st
import requests
import os
from dotenv import load_dotenv

load_dotenv()

WEATHER_API_KEY = os.getenv("WEATHER_API_KEY")

st.set_page_config(page_title="Weather App", page_icon="🌦️")

st.title("📍 Live Weather App")

def get_location():
    response = requests.get("http://ip-api.com/json/")
    data = response.json()
    return data["city"], data["lat"], data["lon"], data["country"]

def get_weather(lat, lon):
    url = (
        f"https://api.openweathermap.org/data/2.5/weather"
        f"?lat={lat}&lon={lon}&units=metric&appid={WEATHER_API_KEY}"
    )
    response = requests.get(url)
    return response.json()

city, lat, lon, country = get_location()
weather = get_weather(lat, lon)

if weather.get("cod") != 200:
    st.error("Unable to fetch weather data.")
else:
    st.subheader(f"Weather in {city}, {country}")

    col1, col2 = st.columns(2)

    with col1:
        st.metric("Temperature (°C)", weather["main"]["temp"])
        st.metric("Feels Like (°C)", weather["main"]["feels_like"])

    with col2:
        st.metric("Humidity (%)", weather["main"]["humidity"])
        st.metric("Wind Speed (m/s)", weather["wind"]["speed"])

    st.write("**Condition:**", weather["weather"][0]["description"].title())