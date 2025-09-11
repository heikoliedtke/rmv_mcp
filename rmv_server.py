#create a simple mcp server using fastmcp. create a dummyfunction called destinationbard
from fastmcp import FastMCP
import os
import requests
import json
from dotenv import load_dotenv
BASE_URL = "https://www.rmv.de/hapi"

#load an environment variable from .env


load_dotenv() 
ACCESS_ID = os.getenv("ACCESS_ID")
mcp = FastMCP(name="RMV MCP")


@mcp.tool
def get_nearbystations(lat:float, long:float):
    """
    Use this to get the list of nearby public transport stations of a given coordinate in latitude and longitude.

    """
    if ACCESS_ID == "YOUR_ACCESS_ID":
        return "Please replace 'YOUR_ACCESS_ID' with your actual RMV API accessId."

    endpoint = f"{BASE_URL}/location.nearbystops"
    params = {
        "accessId": ACCESS_ID,
        "originCoordLong":long,
        "originCoordLat":lat,
        "format": "json",
        "type": "S",
        "maxNo": 5,
    }
    try:
        response = requests.get(endpoint, params)
        response.raise_for_status()  # Raise an exception for bad status codes
        return response.json()
    except requests.exceptions.JSONDecodeError:
        return f"Error: Failed to decode JSON. Response text was: {response.text}"
    except requests.exceptions.RequestException as e:
        return f"An error occurred: {e}"

@mcp.tool
def get_departureboard(id:str):
    """
    Use this to get all public transport departures for a given station. Public transport can be either Bus, Train, Tram.
    You need to know the id of the station!
    """
    #id="A=1@O=Trebur Tannenweg@X=8412105@Y=49929442@U=80@L=3014302@"
    if ACCESS_ID == "YOUR_ACCESS_ID":
        return "Please replace 'YOUR_ACCESS_ID' with your actual RMV API accessId."
    endpoint = f"{BASE_URL}/departureBoard"
    params = {
        "accessId": ACCESS_ID,
        "id":id,
        "duration": "60",
        "type": "DEP",
        "format": "json",
    }
    try:
        response = requests.get(endpoint, params)
        response.raise_for_status()  # Raise an exception for bad status codes
        data = response.json()
        # Pretty-printing the JSON response can be helpful for debugging
        # print(json.dumps(data, indent=2)) # This can be noisy, let's comment it out.
        return data
    except requests.exceptions.JSONDecodeError:
        return f"Error: Failed to decode JSON. Response text was: {response.text}"
    except requests.exceptions.RequestException as e:
        return f"An error occurred: {e}"

@mcp.prompt
def get_users_stations_prompt(city: str) -> str:
    """Finds RMV stations in a given city"""
    return f"""
    Can you find RMV stations in {city}. List the first 10 stations with Station ID and their names.
    """

@mcp.prompt
def get_departures_hauptwache_prompt() -> str:
    """Finds the next departures of S8 or S9 from Frankfurt Hauptwache to Wiesbaden"""
    return f"""
    Can you find the next RMV departures from the station "Frankfurt, Hauptwache" to Wiesbaden.
    Please show only departures using S8 or S9.
    Please show only departures for the next 45min.
    Prepare a nice structured table. The table should have the following schema: "LINE", "DESTINATION", "Planned Departure", "Actual Departure", "Platform"
    Inform about any possible impediments on the way.
    """




if __name__ == "__main__":
    mcp.run()
