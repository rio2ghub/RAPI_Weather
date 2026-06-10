# AccuWeather 7-Day Forecast Client

This Python script fetches a 7-day weather forecast from the AccuWeather REST API for a given city (default: **Bengaluru**) and plots the minimum and maximum temperatures using `matplotlib`.

## Setup

1. **Create a virtual environment** (recommended to isolate dependencies):
   ```powershell
   python -m venv .venv            # Windows
   .\.venv\Scripts\Activate.ps1 # PowerShell
   # or
   .\.venv\Scripts\activate     # cmd.exe
   ```
2. **Obtain an API key** from [AccuWeather Developer](https://developer.accuweather.com/).
3. **Set the environment variable**:
   ```bash
   set ACCUWEATHER_API_KEY=your_api_key_here   # Windows cmd
   # or
   $env:ACCUWEATHER_API_KEY="your_api_key_here"  # PowerShell
   ```
4. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

   > **Tip:** You can automate the environment creation, activation and
   > dependency install by running the bundled PowerShell helper:
   > ```powershell
   > .\setup_env.ps1
   > ```
   > It ensures a custom `.venv` directory is used and that all libraries are
   > confined to that virtual environment (which is excluded via `.gitignore`).

## Usage

Run the script directly:

```bash
python weather_client.py            # defaults to Bengaluru
python weather_client.py "New York"  # specify another city
```

A plot window will appear showing the next 7 days' min/max temperatures.

## Notes

- The script uses metric units (°C). Change `metric` parameter in the API call to `False` for °F.
- If the city name yields multiple results, the first match is used.
