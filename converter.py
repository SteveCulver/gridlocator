from coordinate import Coordinate
from gridlocator import GridLocator
from itertools import accumulate
from constants import (
    LONG_DIMENSION,
    LAT_DIMENSION,
    FIELD_INDEX_TO_CHAR_MAP,
    SUBSQUARE_INDEX_TO_CHAR_MAP,
    FIELD_CHAR_TO_INDEX_MAP,
    SUBSQUARE_CHAR_TO_INDEX_MAP
)

# Returns gridlocator with subsquare precision
def coordinate_to_gridlocator(coordinate):
    # Scale originally goes from - to +, so we add 180 to longitude and 90 to latitude, to make their values positive
    long = coordinate.long + 180
    lat = coordinate.lat + 90

    long = round(long, 6)
    lat = round(lat, 6)

    grid_locator = ""

    # First Pair - Field - base 18 (A-R), 20d long x 10d lat
    field_long = long // 20
    field_lat = lat // 10
    grid_locator += FIELD_INDEX_TO_CHAR_MAP[field_long] + FIELD_INDEX_TO_CHAR_MAP[field_lat]

    # Second Pair - Square - base 10 (0-9), 2d long x 1d lat
    long_remaining = round(long % 20, 6)
    lat_remaining = round(lat % 10, 6)
    square_long = int(long_remaining // 2) # 2 degrees
    square_lat = int(lat_remaining // 1) # 1 degree

    grid_locator += str(square_long) + str(square_lat)

    # Third Pair - Subsquare - Base 24 (A-X), 5m long x 2.5m lat
    # We need to divide original remaining latitude and longitude (in degrees) by the subsquare units (in minutes)
    # 5m long = 1/12 degrees, 2.5m lat = 1/24 degrees
    long_remaining = round(long_remaining % 2, 6)
    lat_remaining = round(lat_remaining % 1, 6)
    subsquare_long = int(long_remaining / (1/12)) # 1/12 degrees
    subsquare_lat = int(lat_remaining / (1/24)) # 1/24 degrees
    grid_locator += SUBSQUARE_INDEX_TO_CHAR_MAP[subsquare_long] + SUBSQUARE_INDEX_TO_CHAR_MAP[subsquare_lat]

    # # Fourth Pair - Extended-square - Base 10, 0.5m long x 0.25m lat
    # # We need to divide original remaining latitude and longitude (in degrees) by the extended-square units (in minutes)
    # # 0.5m long = 1/120 degrees, 0.25m lat = 1/240 degrees
    # long_remaining = round(long_remaining % (1/12), 6)
    # lat_remaining = round(lat_remaining % (1/24), 6)
    # print("fourth pair", long_remaining, lat_remaining)
    # print(long_remaining / (1/120), lat_remaining / (1/240))
    # extended_square_long = int(long_remaining / (1/120)) # 1/120 degrees
    # extended_square_lat = int(lat_remaining / (1/240)) # 1/240 degrees
    # print("ee - indices", extended_square_long, extended_square_lat)
    # grid_locator += str(extended_square_long) + str(extended_square_lat)

    # # Fifth Pair - Extended-extended-square - Base 24
    # long_remaining = round(long_remaining % (1/120), 6)
    # lat_remaining = round(lat_remaining % (1/240), 6)
    # print("fifth pair", long_remaining, lat_remaining)
    # print(long_remaining / (1/2880), lat_remaining / (1/5760))
    # extended_extended_square_long = int(long_remaining / (1/2880))
    # extended_extended_square_lat = int(lat_remaining / (1/5760))
    # print("ees - indices", extended_extended_square_long, extended_extended_square_lat)
    # grid_locator += SUBSQUARE_INDEX_TO_CHAR_MAP[extended_extended_square_long] + SUBSQUARE_INDEX_TO_CHAR_MAP[extended_extended_square_lat]
    
    return GridLocator(grid_locator)

# Returns coordinate representing southwest corner of grid square
# Currently hard-coded to return 6 decimal places of precision
def gridlocator_to_coordinate(gridlocator):
    locator = gridlocator.locator
    
    # Given EM17iq23
    long_list = list(locator[::2]) #E1i2
    for index,c in enumerate(long_list):
        if not c.isalpha():
            continue
        elif index == 0:
            long_list[index] = FIELD_CHAR_TO_INDEX_MAP[c]
        else:
            long_list[index] = SUBSQUARE_CHAR_TO_INDEX_MAP[c]

    lat_list = list(locator[1::2]) #M7q3
    for index,c in enumerate(lat_list):
        if not c.isalpha():
            continue
        elif index == 0:
            lat_list[index] = FIELD_CHAR_TO_INDEX_MAP[c]
        else:
            lat_list[index] = SUBSQUARE_CHAR_TO_INDEX_MAP[c]    

    factors = [18, 10, 24, 10, 24]
    long_factors = list(accumulate(factors, lambda x,y: round(x/y, 6), initial=LONG_DIMENSION))[1::]
    lat_factors = list(accumulate(factors, lambda x,y: round(x/y, 6), initial=LAT_DIMENSION))[1::]
    long_sum = 0.0
    lat_sum = 0.0
    for index, val in enumerate(long_list):
        long_sum += round(float(val) * long_factors[index], 6)
    for index, val in enumerate(lat_list):
        lat_sum += round(float(val) * lat_factors[index], 6)

    long_sum -= 180
    lat_sum -= 90

    long_sum = round(long_sum, 6)
    lat_sum = round(lat_sum, 6)

    return Coordinate(lat=lat_sum, long=long_sum)
