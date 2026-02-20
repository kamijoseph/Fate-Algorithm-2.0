
# weather tracker
import requests

class WeatherTracker:
    def __init__(self, api_key):
        self.api_key = api_key
        self.base_url = "https://api.openweathermap.org/data/2.5"

    # fetch weather info function
    def fetch_weather(self, location:str) -> dict:

        try:
            url = f"{self.base_url}weather?q={location}&appid={self.api_key}&units=metric"
            response = requests.get(url)
            if response.status_code == 200:
                data = response.json()
                weather_info = {
                    "location": data['name'],
                    "temperature": data['main']['temp'],
                    "description": data['weather'][0]['description'],
                    "humidity": data['wind']['speed'],
                    "windspeed": data['wind']['speed']
                }
                return weather_info
            else:
                return None

        except Exception as e:
            print(e)
        
    # fetch forecast function
    def featch_forecast(self, location:str) -> list:

        try:
            url = f"{self.base_url}forecast?q={location}&appid={self.api_key}&units=metric"
            response = requests.get(url)
            if response.status_code == 200:
                data = response.json()
                forecasts = []
                for entry in data["list"][:5]:
                    forecast = {
                        "datetime": entry['dt_text'],
                        "temperature": entry['main']['temp'],
                        "description": entry['weather'][0]['description']
                    }
                    forecasts.append(forecast)
                return forecasts
            else:
                return None
        
        except Exception as e:
            print(e)
    
    # fetch alerts function
    def fetch_alerts(self, location:str):
        
        try:
            
            url = f"{self.base_url}alerts?q={location}&appid={self.api_key}"
            response = requests.get(url)
            if response.status_code == 200:
                data = response.json()
                alerts = data.get('alerts', [])
                return alerts if alerts else "no weather alerts."
            else:
                return None

        except Exception as e:
            print(e)

def main():

    api_key = " "
    tracker = WeatherTracker(api_key)
    location = input("enter location. (nairobi, moscow, etc ...)").strip()
    print(f"\ncurrent weather for {location}\n")

    # 888888888888888888888888888888888888888888888888888888
    # show weather
    print(f"\ncurrent weather for {location}\n")
    weather = tracker.fetch_weather(location)
    if weather:
        print(f"Location: {weather['location']}")
        print(f"Temperature: {weather['temperature']} °C")
        print(f"Description: {weather['description']}")
        print(f"Humidity: {weather['humidity']}%")
        print(f"Wind Speed: {weather['wind_speed']} m/s")
    else:
        print("could not fetch weather data:\n")

    # 8888888888888888888888888888888888888888888888888888888
    # show forecasts
    print(f"\n--- weather forecast ---\n")
    forecast = tracker.featch_forecast(location)
    if forecast:
        for entry in forecast:
            print(
                f"date & time: {entry['datetime']}, temperature: {entry['temperature']} celcius, desc: {entry['description']}"
            )
    else:
        print("could not fetch forecast data")

    # 8888888888888888888888888888888888888888888888888888888
    # show alert
    print("\n--- weather alerts ---\n")
    alerts = tracker.fetch_alerts(location)
    if alerts:
        if isinstance(alerts, str):
            print(alerts)
        else:
            for alert in alerts:
                print(
                    f"alert: {alert['event']} - {alert['description']}"
                )
    else:
        print("could not fetch alert data\n")

if __name__ == "__main__":
    main()