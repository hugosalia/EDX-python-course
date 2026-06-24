# https://itunes.apple.com/search?entity=song&limit=1&term=weezer
# If you go to this url, you get a json from itunes.
# json = javascrip object notation. Used nowadays as a standard language for data.

import json
import requests
import sys

if len(sys.argv) != 2:
    sys.exit()

#response = requests.get("https://itunes.apple.com/search?entity=song&limit=1&term=" + sys.argv[1])
#print(response.json())
# It's like the json from above but now in a format od python dictionary.
# Now, below, we will turn it more readable.
#print (json.dumps(response.json(), indent = 2))

response = requests.get("https://itunes.apple.com/search?entity=song&limit=50&term=" + sys.argv[1])
x = response.json()
for result in x["results"]:
    print(result["trackName"])