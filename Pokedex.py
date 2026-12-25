#This is my attempt at creating a tree in python

import requests

base_url = "https://pokeapi.co/api/v2/"

def get_pokemon_info(name):
    url = f"{base_url}pokemon/{name}"
    response = requests.get(url)

    if response.status_code == 200:
        return response.json()
    elif response.status_code == 404:
        print(f"No Pokemon called '{name}' was found. Check the spelling and try again.\n")
        return None
    else:
        print(f"Failed to retrieve data {response.status_code}\n")
        return None


def get_pokemon_ability(name):
    url = f"{base_url}ability/{name}"
    response = requests.get(url)

    if response.status_code == 200:
        return response.json()
    else:
        return None

def get_pokemon_moves(name):
    url = f"{base_url}move/{name}"
    response = requests.get(url)

    if response.status_code == 200:
        return response.json()
    else: 
        return None

#def get_pokemon_form(name):
    url = f"{base_url}pokemon-form/132/{name}"
    response = requests.get(url)

    if response.status_code == 200:
        return response.json()
    else:
        return None
    
# Keep asking until a Pokemon is found
pokedex = None
while pokedex is None:
    # PokeAPI writes names like "Mr. Mime" as "mr-mime"
    name = input("Pokemon: ").strip().lower().replace(".", "").replace(" ", "-")
    if name:
        pokedex = get_pokemon_info(name)

ability = get_pokemon_ability(name)
move = get_pokemon_moves(name)
#form = get_pokemon_form(name)

print(pokedex.keys())

print("\n===== POKEDEX =====")
print(f"\nName: {pokedex['name'].capitalize()}\n")
print(f"|-- ID: {pokedex["id"]}")
# PokeAPI gives height in tenths of a meter and weight in tenths of a kilogram
print(f"|-- Height: {pokedex["height"] / 10} m")
print(f"|-- Weight: {pokedex["weight"] / 10} kg")

#print("\n|--Forms")
#for form in pokedex['forms']:
    #print(f"|-- {form['forms']['name']}")
    
print("\n|--Abilities")
for ability in pokedex['abilities']:
    print(f"|-- {ability['ability']['name'].capitalize()}")

print("\nMoves")
for move in pokedex['moves']:
    print(f"|--- {move['move']['name']}")


print("\n|-- Forms")

forms = pokedex['forms']

if forms:
    forms_url = forms[0]['url']
    response = requests.get(forms_url)
        
    if response.status_code == 200:
        form_data = response.json()
        print(f"- {form_data['name'].capitalize()}")

print("\n|-- Locations")

location_url = pokedex['location_area_encounters']
response = requests.get(location_url)

if response.status_code == 200:
    locations = response.json()

    if locations:
        for loc in locations:
            print(f" |-- {loc['location_area']['name'].capitalize()}")
    else:
        print("\t|--None found")