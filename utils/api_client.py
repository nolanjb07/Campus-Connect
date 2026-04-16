import requests

class APIClient:
    """
    
    A simple API client to fetch weather data from a public API.
    Attributes:
    -----------
    api_key: str
    The API key for authenticating with the weather API.
    base_url: str
    The base URL of the weather API.
    Methods:
    -----------
    __init__(self, api_key):
    Initializes the API client with the given API key.
    get_weather(self, location):
    Fetches the current weather for the specified location.
    """
    # Update with your API implementation
    def __init__(self, api_key):
        """
        
        Initializes the API client with the given API key.
        Parameters:
        -----------
        api_key: str
        The API key for authenticating with the weather API.
        """    
        self.api_key = "e7ef1927b010048a7d787008c3c9b847"
        self.base_url = "http://api.weatherstack.com/current"

    def get_weather(self, location):
        """
        
        Fetches the current weather for the specified location.
        Parameters:
        -----------
        location: str
        The location for which to fetch the weather (e.g., "Adrian, MI").
        Returns:
        -----------
        dict
        A dictionary containing the current temperature and weather condition, or None if the request fails.
        """
        params = {"access_key": self.api_key, "query": location}
        response = requests.get(self.base_url, params=params)
        
        if response.status_code != 200:
            print("Weather API error:", response.text)
            return {
                "temperature": None,
                "condition": "Unavailable"
            }
        
    
        data = response.json()

        # halndeling API errors
        if "current" not in data:
            print("Weather API error:", data.get("error", "Unknown error"))
            return {
            "temperature": None,
            "condition": "Unavailable"
            }

        weather = {
            "temperature": data['current']['temperature'],
            "condition": data['current']['weather_descriptions'][0]
        }
        
        return weather
        
