from coordinate import Coordinate
from gridlocator import GridLocator
import converter
import argparse

def main():
    parser = argparse.ArgumentParser(description="Encodes coordinates to gridlocator or decodes gridlocator to coordinates.")
    subparsers = parser.add_subparsers(help="available commands", required=True)
    
    # decode subcommand
    decode_parser = subparsers.add_parser("decode", help="decode a gridlocator into coordinates")
    decode_parser.add_argument("gridlocator", help="gridlocator string to decode")

    # encode subcommand
    encode_parser = subparsers.add_parser("encode", help="encode coordinates into a gridlocator")
    encode_parser.add_argument("latitude", type=float, help="latitude of coordinates to encode")
    encode_parser.add_argument("longitude", type=float, help="longitude of coordinates to encode")

    args = parser.parse_args()
    dict_args = vars(args)
    
    if "gridlocator" in dict_args:       
        if args.gridlocator is not None:
            gl = GridLocator(args.gridlocator)
            coordinates_from_gl = converter.gridlocator_to_coordinate(gl)
            print(f"{coordinates_from_gl.lat}, {coordinates_from_gl.long}")
    elif "latitude" in dict_args and "longitude" in dict_args:
        if args.latitude is not None and args.longitude is not None:
            coords = Coordinate(lat=args.latitude, long=args.longitude)
            gl_from_coordinates = converter.coordinate_to_gridlocator(coords)
            print(f"{gl_from_coordinates.locator}")

if __name__ == "__main__":
    main()