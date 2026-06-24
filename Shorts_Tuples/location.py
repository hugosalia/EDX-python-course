# we will use sys.getsizeof() gives the size in bytes of any value or object.
import sys

# Tuple: Two values that combined to one value
def main():
    coordinates = (42.376, -71.115)
    latitude, longitude = coordinates
    print(f"Latitude:{coordinates[0]}")
    print(f"Longitude:{coordinates[1]}")
    print(f"Latitude:{latitude}")
    print(f"Longitude:{longitude}")
    # Tuples, primarly cannot have theirs values changed. If you run the line below you will see that.
    #coordinates[0] = 200
    # Tuples occupy less space in bytes.
    coordinates_list = [42.376, -71.115]
    print (f"{sys.getsizeof(coordinates)} bytes")
    print (f"{sys.getsizeof(coordinates_list)} bytes")

main()