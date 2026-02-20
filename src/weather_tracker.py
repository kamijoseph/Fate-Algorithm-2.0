
# weather tracker
import requests

class WeatherTracker:
    def __init__(self, api_key):
        self.api_key = api_key
        self.base_url = "https://api.openweathermap.org/data/2.5"

    def fetch_weather(self, location:str) -> dict:
        pass

    def featch_forecast(self, location:str) -> dict:
        pass

    def fetch_alerts(self, location:str):
        pass

def main():
    pass


if __name__ == "__main__":
    main()