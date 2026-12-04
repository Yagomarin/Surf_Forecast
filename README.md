 Oregon Surf Forecaster

Oregon Surf Forecaster is my Python project for looking up ocean conditions at Oregon beaches. The user chooses a beach, and the program matches it with a NOAA buoy station.

## What it does right now

- Lets the user choose Short Sands, Cannon Beach, Pacific City, or Seaside.
- Matches the selected beach to a NOAA buoy station number.
- Builds and prints the NOAA URL for that station.

The program does not retrieve or display the buoy data yet. I’m still working on connecting the station URL to the NOAA request and showing the surf information.

## Run it locally

You need Python and the `requests` package. From the project folder, install it with:

```bash
python -m pip install requests
