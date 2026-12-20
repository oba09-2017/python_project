import requests

# get
# post
# put/patch
# delete client/server
# random_joke, /random_ten, /jokes/random, or /jokes/ten , /jokes/random/
#

url = "https://official-joke-api.appspot.com/random_joke"

url_2 = "https://official-joke-api.appspot.com/random_ten"
# making a get request using requests:
response = requests.get(url)
response_2 = requests.get(url_2)


if response.status_code == 200:
    joke = response.json()
    jokes_10 = response_2.json()
    
    print("SINGLE JOKE")
    print("-----------------------------------")
    print(f"Setup: {joke['setup']}")
    print(f"Punchline: {joke['punchline']}")
    
    print("TEN JOKES")
    print("------------------------------------")
    for joke in jokes_10:
        
        print(f"Setup: {joke['setup']}")
        print(f"Punchline: {joke['punchline']}")
else:
    print(f"An error occurred. Request failed with status code: {response.status_code}")