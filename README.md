# Oregon Stoke & Blow

Oregon Stoke & Blow is my Python project for bringing Oregon surf and snow conditions together. I started it because I wanted to explore how weather and ocean data could help people decide where to go outside.

## What it does right now

- Runs a small Flask website.
- Shows an hourly Mt. Bachelor forecast from the National Weather Service.
- Includes a separate Python script that reads current wave and wind observations from NOAA buoy 46089.

The surf data comes from an offshore buoy, so it gives a general ocean snapshot. It does not tell you the exact conditions at a specific beach. The website is still a work in progress, and the surf observations are not connected to the page yet.

## Run it locally

You need Python and the `Flask` and `requests` packages. From the project folder, install them with:

```bash
python -m pip install flask requests