import requests

def get_pokemon_data(pokemon_name):
    response = requests.get(f"https://pokeapi.co/api/v2/pokemon/{pokemon_name}")
    if response.status_code == 200:
        data = response.json()
        return data
    else:
        print("Pokémon not found. Please check the name and try again.")
        return None

def display_pokemon_info(data):
    if data is None:
        return None
    print(f"\nName: {data['name']}")
    print("Types:", ", ".join(t['type']['name'] for t in data['types']))
    print("Abilities:", ", ".join(a['ability']['name'] for a in data['abilities']))

    print("Stats:")
    for stat in data['stats']:
        print(f" - {stat['stat']['name']}: {stat['base_stat']}")

while True:
    pokemon_name = input("Enter a Pokémon name or q to quit: ")
    if pokemon_name == "q":
        print("Bye Bye..")
        break
    pokemon_data = get_pokemon_data(pokemon_name)
    display_pokemon_info(pokemon_data)
    print("\n")



# # pokemon_name = input("Enter Pokémon name: ")

# pokemon_name = input("Enter a Pokemon name: ")
# pokemon_data = get_pokemon_data(pokemon_name)
# display_pokemon_info(pokemon_data)

# import requests

# pokemon_name = input("Enter Pokémon name: ")
# response = requests.get(f"https://pokeapi.co/api/v2/pokemon/{pokemon_name}")
# data = response.json()

# print(f"\nName: {data['name']}")
# print("Types:", ", ".join(t['type']['name'] for t in data['types']))
# print("Abilities:", ", ".join(a['ability']['name'] for a in data['abilities']))

# print("Stats:")
# for stat in data['stats']:
#     print(f" - {stat['stat']['name']}: {stat['base_stat']}")




# import requests

# response = requests.get("https://pokeapi.co/api/v2/pokemon/charmander")
# data = response.json()

# print(f"\nName: {data['name']}")
# print("Types:", ", ".join(t['type']['name'] for t in data['types']))
# print("Abilities:", ", ".join(a['ability']['name'] for a in data['abilities']))

# print("Stats:")
# for stat in data['stats']:
#     print(f" - {stat['stat']['name']}: {stat['base_stat']}")



# import requests


# response = requests.get("https://pokeapi.co/api/v2/pokemon/charmander")
# # response = requests.get("https://pokeapi.co/api/v2/pokemon/pikachu")
# data = response.json()
# print(data)


# import requests

# response = requests.get("https://pokeapi.co/api/v2/pokemon")
# data = response.json()
# print(data["count"])




# import requests

# response = requests.get("https://pokeapi.co/api/v2/not_a_path")
# # data = response.json()
# # print(data)

# print(response.status_code)


# print(response.headers.get('Content-Type'))



# import requests


# response = requests.get("https://pokeapi.co/api/v2/pokemon?limit=5&offset=3")
# # response = requests.get("https://pokeapi.co/api/v2/pokemon?limit=5")
# data = response.json()
# print(data)



# import requests

# response = requests.get("https://pokeapi.co/api/v2/pokemon")
# # data = response.json()
# # print(data)

# data = response.json()

# for pokemon in data["results"]:
#    print(pokemon["name"])

# # response = requests.get("https://pokeapi.co/api/v2/pokemon?limit=10000&offset=0")



# response = requests.get("https://pokeapi.co/api/v2/pokemon?limit=5")



