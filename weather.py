import requests
from datetime import datetime as dt
from logging_config import setup_logger
import configparser
import os 

api_key = os.getenv("weather_api_key")



 # Load the configuration from the config.ini file
config = configparser.ConfigParser()
config.read('config.ini')

# Initialize the logger
logger = setup_logger()


def fetch_weather():
    """Fetch current weather data for a given city."""
    params = {
        "access_key": api_key,
        "query": "New Delhi"
    }

    base_url = 'https://api.weatherstack.com/current'

    try:
        response = requests.get(base_url, params=params)
        if response.status_code == 200:

            data = response.json()
            location = data.get("location", {})
            current = data.get("current", {})
            astro = current.get("astro", {})

            weather_data = {
                'city': location.get('name'),
                'country': location.get('country'),
                'timezone': location.get('timezone_id'),
                'observed_time': dt.strptime(location.get('localtime'), '%Y-%m-%d %H:%M').strftime('%d-%m-%Y %H:%M'),
                'temperature': current.get('temperature'),
                'sunrise': astro.get('sunrise'),
                'sunset': astro.get('sunset'),
                'moonrise': astro.get('moonrise'),
                'moonset': astro.get('moonset'),
                'moonphase': astro.get('moon_phase')
            }
            logger.info(f'Weather info has been fetched successfully : {response.status_code}')
            return weather_data

    except Exception as e:
        logger.error(f"Error processing data: {e}")


# Example usage
if __name__ == "__main__":
    report = fetch_weather()
    print(report)
