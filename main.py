# Program: Oregon Surf Forecaster
# Description: Retrieves NOAA buoy observations and gives a simple estimated surf rating.
# Author: Esteban Yago Marin
# Date Created: November 30, 2026
# Data source: NOAA National Data Buoy Center (NDBC) latest observations.
# https://www.ndbc.noaa.gov/data/latest_obs/

import requests


def select_beach():
    """Ask the user to choose an Oregon beach and return its name and buoy station."""
    beaches = {
        "1": ("Short Sands", "46089"),
        "2": ("Cannon Beach", "46243"),
        "3": ("Pacific City", "46050"),
        "4": ("Seaside", "46029")
    }

    print("Welcome to the Oregon Surf Forecaster!")
    print("1. Short Sands")
    print("2. Cannon Beach")
    print("3. Pacific City")
    print("4. Seaside")

    choice = input("Choose a beach (1-4): ").strip()
    while choice not in beaches:
        choice = input("Invalid choice. Enter 1, 2, 3, or 4: ").strip()

    return beaches[choice]


def get_ocean_data(station_id):
    """Fetch one NOAA station report and return the surf measurements it contains that i slected and filtered."""
    url = f"https://www.ndbc.noaa.gov/data/latest_obs/{station_id}.txt"
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    lines = response.text.splitlines()

    swell = [line for line in lines if line.startswith("Swell:")]
    wind_waves = [line for line in lines if line.startswith("Wind Wave:")]
    periods = [line for line in lines if line.startswith("Period:")]
    directions = [line for line in lines if line.startswith("Direction:")]
    wind = [line for line in lines if line.startswith("Wind:")]

    if not swell or not wind_waves or len(periods) < 2 or len(directions) < 2 or not wind:
        raise ValueError("NOAA did not provide all the measurements this program needs.")

    wind_parts = wind[0].split()
    data = {
        "Swell height": float(swell[0].split()[1]),
        "Wind wave height": float(wind_waves[0].split()[2]),
        "Swell period": float(periods[0].split()[1]),
        "Wind wave period": float(periods[1].split()[1]),
        "Swell direction": directions[0].split()[1],
        "Wind wave direction": directions[1].split()[1],
        "Wind direction": wind_parts[1],
        "Wind speed": float(wind_parts[3]),
        "Data outdated": any("more than two hours old" in line for line in lines)
    }
    return data


def rate_surf(data):
    """Apply a simple class-project scoring rule and return its score and rating."""
    score = 0

    if 2 <= data["Swell height"] <= 6:
        score += 2
    elif data["Swell height"] <= 8:
        score += 1

    if data["Swell period"] >= 12:
        score += 2
    elif data["Swell period"] >= 8:
        score += 1

    if data["Wind speed"] <= 10:
        score += 2
    elif data["Wind speed"] <= 15:
        score += 1

    if data["Wind direction"] in {"E", "ENE", "ESE", "NE", "SE"}:
        score += 1

    if score >= 6:
        rating = "Good"
    elif score >= 4:
        rating = "Fair"
    else:
        rating = "Poor"

    return score, rating


def main():
    """Run the beach selection, NOAA lookup, and surf rating."""
    beach_name, station_id = select_beach()

    try:
        data = get_ocean_data(station_id)
    except (requests.RequestException, ValueError, IndexError) as error:
        print(f"Could not get a complete NOAA report for {beach_name}: {error}")
        return

    print(f"\nCurrent buoy observations for {beach_name}:")
    for label, value in data.items():
        if label != "Data outdated":
            print(f"{label}: {value}")

    if data["Data outdated"]:
        print("WARNING: NOAA says this data may be more than two hours old.")

    score, rating = rate_surf(data)
    print(f"\nEstimated surf rating: {rating} ({score}/7)")
    print("This is a simple estimate from offshore buoy data, not a beach-specific forecast.")


if __name__ == "__main__":
    main()
