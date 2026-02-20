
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
            print("error fetching the data:\n", e)
        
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
            print("error fetching forecast data:\n", e)
    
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
            print("error fetching alerts:\n", e)

def main():

    api_key = " "
    tracker = WeatherTracker(api_key)
    location = input("enter location. (nairobi, moscow, etc ...)").strip()
    print(f"\ncurrent weather for {location}\n")

    weather = tracker.fetch_weather(location)
    if weather:
        print(f"Location: {weather['location']}")
        print(f"Temperature: {weather['temperature']} °C")
        print(f"Description: {weather['description']}")
        print(f"Humidity: {weather['humidity']}%")
        print(f"Wind Speed: {weather['wind_speed']} m/s")



if __name__ == "__main__":
    main()