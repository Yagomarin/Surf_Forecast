# Program: Oregon Surf Forecaster
# Description: A program that retrieves ocean data and evaluates
# surf conditions for selected Oregon beaches.
# Author: Esteban Yago Marin
# Date Created: November 30, 2026

import requests

def select_beach():
    '''This function asks teh user which beach break they would like to see the forecast for that beach'''
    beaches = { "1": "Short Sands" , "2":"Cannon Beach","3":"Pacific City", "4": "Seaside"}
    welcome = input("Welcome to The oregon Surf forecaster! Please select a break: \n1. " \
        "Short Sands \n2. Cannon beach \n3. Pacific City \n4. Seaside \n Enter Your Selection(1,2,3,4): ")

    while True:
        if welcome in beaches:
            return(beaches[welcome])
            break
            
        else:
            print("Invalid Input Try again(1,2,3,4)")
            welcome = input("Welcome to The oregon Surf forecaster! Please select a break: \n1. " 
            "Short Sands \n2. Cannon beach \n3. Pacific City \n4. Seaside \n Enter Your Selection(1,2,3,4): ")

selected_beach = select_beach()
print(selected_beach)
def get_ocean():
    stations = {
    "Short Sands" :"46089",
    "Cannon beach" : "46243",
    "Pacific City" : "46050",
    "Seaside" : "46029"
}
    spot_check = ""
    for station, number in stations.items():
        if station == selected_beach:
            spot_check = number
            link = f"https://www.ndbc.noaa.gov/data/latest_obs/{spot_check}.txt"
            print (link)

            
    '''Retrieve the data using an API and apply a 10 second timeout'''
    
get_ocean()
'''
    raw_data = requests.get(link,timeout=10)
    return raw_data.text


print(get_ocean())
ocean_data = get_ocean()
ocean_data = ocean_data.splitlines()
for ocean in ocean_data:
    if "Swell" in ocean:
        print(ocean)
        parts = ocean.split()
        height = parts[1]
        height = float(height)
        print(f"{height}ft")
    if "Period" in ocean:
        print(ocean)
        parts = ocean.split()
        time = parts[1]
        time = float(time)
        print(f"{time}sec")
'''

