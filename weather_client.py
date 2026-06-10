import os
import sys
import requests
import matplotlib.pyplot as plt
from datetime import datetime


# ---------- Model / API client ----------
class AccuWeatherApi:
    """Simple wrapper around the portions of the AccuWeather REST API we need."""

    BASE_URL = "http://dataservice.accuweather.com"

    def __init__(self, api_key: str):
        self.api_key = api_key

    def get_location_key(self, city_name: str) -> str:
        """Search for a city and return its location key."""
        url = f"{self.BASE_URL}/locations/v1/cities/search"
        params = {"apikey": self.api_key, "q": city_name}
        r = requests.get(url, params=params, timeout=10)
        r.raise_for_status()
        results = r.json()
        if not results:
            raise ValueError(f"No location found for '{city_name}'")
        # take the first result
        return results[0]["Key"]

    def get_five_day_forecast(self, location_key: str) -> dict:
        """Return the JSON payload for a 5-day forecast for the given location key."""
        url = f"{self.BASE_URL}/forecasts/v1/daily/5day/{location_key}"
        params = {"apikey": self.api_key, "metric": True}
        r = requests.get(url, params=params, timeout=10)
        r.raise_for_status()
        return r.json()


# ---------- ViewModel ----------
class ForecastViewModel:
    """Holds data for the 5-day forecast and exposes it to a view."""

    def __init__(self, city: str, client: AccuWeatherApi):
        self.city = city
        self._client = client
        self.dates: list = []
        self.temps_min: list = []
        self.temps_max: list = []

    def load(self):
        """Fetch data from the API and populate the model state."""
        location_key = self._client.get_location_key(self.city)
        data = self._client.get_five_day_forecast(location_key)
        self._populate(data)

    def _populate(self, forecast_json: dict):
        daily = forecast_json.get("DailyForecasts", [])
        if not daily:
            raise ValueError("Forecast payload has no DailyForecasts")

        self.dates = [datetime.fromtimestamp(f["EpochDate"]).date() for f in daily]
        self.temps_min = [f["Temperature"]["Minimum"]["Value"] for f in daily]
        self.temps_max = [f["Temperature"]["Maximum"]["Value"] for f in daily]


# ---------- View ----------
class ForecastView:
    """Responsible for presenting the ViewModel data."""

    @staticmethod
    def plot(vm: ForecastViewModel):
        plt.figure(figsize=(10, 5))
        plt.plot(vm.dates, vm.temps_min, marker="o", label="Min temp")
        plt.plot(vm.dates, vm.temps_max, marker="o", label="Max temp")
        plt.fill_between(vm.dates, vm.temps_min, vm.temps_max, alpha=0.2)
        plt.title(f"5-Day Forecast for {vm.city}")
        plt.xlabel("Date")
        plt.ylabel("Temperature (°C)")
        plt.legend()
        plt.grid(True)
        plt.tight_layout()
        plt.show()


# ---------- Utility ----------

def get_api_key():
    """Retrieve the AccuWeather API key from an environment variable."""
    key = os.getenv("AC_WEATHER_API_KEY")
    if not key:
        raise RuntimeError("Please set the AC_WEATHER_API_KEY environment variable.")
    return key


# ---------- Application entry point ----------

def main():
    city = "Bengaluru"
    if len(sys.argv) > 1:
        city = " ".join(sys.argv[1:])
    try:
        api_key = get_api_key()
        client = AccuWeatherApi(api_key)
        vm = ForecastViewModel(city, client)
        vm.load()
        ForecastView.plot(vm)
    except Exception as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
