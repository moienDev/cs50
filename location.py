import sys

def main():
    coordinated_tuple = (41.376,-71.115)
    coordinated_list = [41.376,-71.115]


    print(f"{sys.getsizeof(coordinated_tuple)} bytes")    
    print(f"{sys.getsizeof(coordinated_list)} bytes")    

    # lat = coordinated[0]
    # lat,lon = coordinated
    # print(lat,lon)
    # print(f"lat : {coordinated[0]}")


main()