import requests


# get
# post
# put/patch
# deltle client/server
# random_joke, /random_ten, /jokes/random, or /jokes/ten , /jokes/random/
#

url = "https://official-joke-api.appspot.com/random_ten"

response = requests.get(url)

if response.status_code == 200:
    print(response.json())
else:
    print(f"An error occured. resquest failed with status code: {response.status_code}")