import geocoder
import requests
from datetime import date

def get_city_coordinates(city_name):
    city = geocoder.arcgis("Иркутск")
    latitude = city.json['lat']
    longitude = city.json['lng']
    return (latitude, longitude)


# return today date in format yyyy-mm-dd
def get_today_date():
    today = date.today()
    return f"{today.year:04d}-{today.month:02d}-{today.day:02d}"



def request_sunrise_sunset_daylen_info(latitude, longitude, date):
    url = "https://api.sunrise-sunset.org/json"
    params = {
        "lat": latitude,
        "lng": longitude,
        "date": date
    }
    response = requests.get(url, params=params)
    if response.status_code != 200:
        raise Exception("Error: request to sunrise-sunset.org API is not successful.")
    response_dict = response.json()["results"]
    day_len = response_dict["day_length"]
    sunrise = response_dict["sunrise"]
    sunset = response_dict["sunset"]
    return (sunrise, sunset, day_len)


# weatherapi.com - get current weather information using api key
# you need to pass date in format yyyy-mm-dd from 2010-01-01 to today date
def request_day_nigh_temperature(city, date):
    url = "http://visual-crossing-weather.p.rapidapi.com/forecast"
    api_key = "ac20b98b62mshdf210635efd8116p13b19ajsn40ba5e9150bc"
    params = {
        "contentType": "json",
        "unitGroup": "metric",
        "aggregateHours": "24",
        "location": city
    }
    headers = {
        "x-rapidapi-key": api_key,
        "x-rapidapi-host": "visual-crossing-weather.p.rapidapi.com",
        "Content-Type": "application/json"
    }
    response = requests.get(url, headers=headers, params=params)
    response.raise_for_status()
    print(response.json())


def main():
    print("Sunrise and sunset time, day length in Irkutsk today!")
    latitude, longitude = get_city_coordinates("Irkutsk")
    today = get_today_date()
    try:
        sunrise, sunset, day_len = request_sunrise_sunset_daylen_info(latitude, longitude, today)
        print(f"Sunrise time: {sunrise} UTC")
        print(f"Sunset time: {sunset} UTC")
        print(f"Day length: {day_len}")
    except Exception as e:
        print(e)
    request_day_nigh_temperature("Irkutsk", "2025-03-24")


if __name__ == "__main__":
    main()
