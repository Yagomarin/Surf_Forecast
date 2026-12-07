# Oregon Surf Forecaster

This is my Python project for checking surf observations at a few Oregon coast locations. I wanted to make something connected to surfing that I could use and keep improving.

## What it does

- Lets you choose Short Sands, Cannon Beach, Pacific City, or Seaside.
- Gets the latest available observations from a nearby NOAA buoy.
- Displays swell and wind-wave height, period, direction, wind speed, and wind direction.
- Uses a simple scoring system to give a Poor, Fair, or Good rating.
- Warns you if the buoy report says its data may be more than two hours old.

The rating is an estimate based on conditions I chose for this project. A buoy is offshore, so it does not show the exact conditions at a particular beach.

## How to run it

You need Python and the `requests` package. From the project folder, install the package and run the program:

```bash
python -m pip install requests
python main.py