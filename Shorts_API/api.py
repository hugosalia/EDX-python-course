# Api is aplication program interface, that makes the conection between you and some server in the internet ou to another code,
# Examples are PIX's, apps of travelling or "enter with google", letting google make the bridge between you and the site.

# Acess the Art Institute of Chicago
# GET /artworks/search

import requests

def main():
    print("Search the Art Institute of Chicago!")
    artist = input("Artist: ") # Example: Monet
    # try to get the connection with site and get the data.
    try:
        # on the documentation you can see the "q" is a parameter for query
        response = requests.get("https://api.artic.edu/api/v1/artworks/search",
                                 {"q": artist})
        # raise_for_status() check if response work as intended
        response.raise_for_status()
    except requests.HTTPError:
        print("Couldn't complete request")
        # End the program
        return
    
    # Convert to json. Is a collective of keys and values.
    content = response.json()
    #print (content)
    # Readind the documentation from this institue you can find "data"
    for artwork in content["data"]:
        print(f"*{artwork['title']}")


main()

