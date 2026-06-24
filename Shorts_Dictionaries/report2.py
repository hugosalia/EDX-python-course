def main():
    spacecraft = {"name":"James Webb Space Telescope"}
    spacecraft.update({"distance": 0.01, "orbit": "Sun"})
    print(create_report(spacecraft))

def create_report(spacecraft):
    return f"""
    ========== REPORT ==========

    Name: {spacecraft.get("name", "Unknwon")}
    Distance: {spacecraft.get("distance", "Unknown")} AU
    Orbit: {spacecraft.get("orbit", "Unknown")} AU
    Year of launch: {spacecraft.get("year", "Unknown")} AU

    ============================
    """
main()

# METHODS OF DICTIONARIES  
# .get() try to acess the value of a key and if not manages it gives the value that you put.
# .keys() acess the keys in dictionary
# Example: if s in spacecraft.keys() do something
# .pop() gives the value of the key in argument and then excludes the key.
# Example: if "distance" in spacecraft.keys() spacecraft.pop("distance")
# .clear() just clear all the dictionay
# .items() select all items in dictionary
# Example for c, s in spacecraft.items() print (f"{c}, {s}) each key and its value associated.