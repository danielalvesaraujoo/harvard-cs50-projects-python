"""
def main():
    coordinates = (42.376, -71.115)
    #print(f"Latitude: {coordinates[0]}")
    #print(f"Longitude: {coordinates[1]}")

    latitude, longitude = coordinates
    print(f"Latitude: {latitude}")
    print(f"Longitude: {longitude}")
main()
"""
import sys

def main():
    coordinate_tuples = (42.376, -71.115) #Assim ocupa menos bytes na memoria
    coordinate_list = [42.376, -71.115]
    print(f"{sys.getsizeof(coordinate_tuples)} bytes")
    print(f"{sys.getsizeof(coordinate_list)} bytes")


main()
