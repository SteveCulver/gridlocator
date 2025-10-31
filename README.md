# Gridlocator
Gridlocator is a tool for converting geographic coordinates (latitude/longitude) to Maidenhead grid locators (and vice-versa).

I created it to get a better understanding of how the Maidenhead system works.

## Installation
- Install uv - https://docs.astral.sh/uv/getting-started/installation/

## Usage
- Navigate to source directory and run `source venv/bin/activate`
- decode gridlocator
  - `uv run main.py decode FN31pr` -> `41.708339, -72.750005`
- encode latitude and longitude coordinates
  - `uv run main.py encode 41.708339 -72.750005` -> `FN31OR`

## Maidenhead Locator System
### About
- The Maidenhead Locator System is a geocoding system used by amateur radio operators to effectively communicate any location in the world in an extremely concise way.
  - Latitude and Longitude refresher interlude:
    - Latitude and Longitude are expressed in Degrees, Minutes, and Seconds (or Decimal Degrees) 
    - Symbol for degrees is a small circle (°), symbol for minutes is an apostrophe ('), symbol for seconds is two apostropes ('')
    - 1 degree is 60 minutes, 1 minute is 60 seconds
    - Decimal degrees = degrees + (minutes/60) + (seconds/3600)
- These maidenhead locators (AKA grid locators, or grid squares) hash latitude and longitude into a short string of characters, using *alternating pairs* of letters and digits, to limit the amount of information required needed to effectively communicate a given location.
  - In each pair (from left to right), the first character encodes LONGITUDE and the second character encodes LATITUDE.
  - These pairs have traditional names, and in the pairs with letters, the range of characters (aka base-encoding) used in each pair varies.
	- Fields - the first pair of letters
      - Base encoding for this pair is 18, encoded with letters A through R
      - Latitude and longitude are divided into 18 bands, creating a world grid of 324 Fields, each of which is 10 degrees latitude by 20 degrees longitude in size
        - Longitude - 360 degrees / 18 = 20 degree increments
        - Latitude - 180 degrees / 18 = 10 degree increments
	- Squares - the second pair of numbers
		- Each Field is broken into 100 smaller units, called Squares
		- Base encoding for these is 10, encoded with digits 0 to 9
		- Each square is 1 degree latitude and 2 degrees longitude (20 degrees long per Field, divided by 10) in size
    		- 1 degree latitude = 10 degrees lat per Field, divided by 10 = 1 degree
    		- 2 degree longitude = 20 degrees long per Field, divided by 10 = 2 degrees
    	- There are 32,400 grid squares (324 fields by 100 squares) in all
    	- Each square is approximately 70 x 100 miles at moderate latitudes
	- Subsquares - the third pair of numbers
    	- Each square is further divided into 576 units, called Subsquares
		- Base encoding for these is 24, encoded with letters A through X
		- Each subsquare is 2.5 minutes of latitude and 5 minutes of longitude in size
			- 2.5 minutes latitude = 1 degrees lat per Square, divided by 24 = 60 minutes / 24 = 2.5 minutes (or 1/24 degrees)
			- 5 minutes longitude = 2 degrees lat per Square, divided by 24 = 120 minutes / 24 = 5 minutes (or 1/12 degrees)
	- Extended-squares - the fourth pair of numbers
    	- Each Subsquare is divided into 100 Extended-squares
		- Base encoding for these is 10, encoded with digits 0 to 9
		- Each Extended-square is 15 seconds of latitude and 30 seconds of longitude
    		- 2.5 minutes lat per subsquare, divided by 10 = 0.25 minutes (or 15 seconds, or 1/240 degrees)
    		- 5 minutes long per subsquare, divided by 10 = 0.5 minutes (or 30 seconds, or 1/120 degrees)
		- Each extended-square is about 700 x 900 meters in size
	- Additional levels of precision are not formally defined, but people commonly repeat alternating subsquare and square rules (base 24, base 10, respectively).
    - EXAMPLE: Given the locator: AB12cd45
        - A1c4 all represent LONGITUDE, B2d5 all represent LATITUDE
        - The first pair of letters 'AB' are the Field
        - The second pair of numbers '12' are the Square
        - The third pair of letters 'cd' are the Subsquare
        - The fourth pair of numbers '45' are the Extended square

### Potential Improvements
Aside from algorithmic improvements, there are some other things I want to get to:
- The algorithm to convert from grid locator to coordinates currently returns the coordinates of the southwestern part of the grid provided, but it would be good to return the center coordinates of the grid, and coordinates of the grid itself.
- Handling the corner cases when longitude is an exact multiple of 20d, or latitude is an exact multiple of 10d. Most implementations do not handle this well or correctly; need to choose the grid-locator letter "above" the correct exact longitude value. e.g. -120 longitude = C, not D. +20d longitude = K, not J.
- Grid locator validation.
- Configurable precision, down to extended-square, extended-extended square, and beyond.
- https://en.wikipedia.org/wiki/Maidenhead_Locator_System indicates subsquares should be uppercase.

### References
- https://en.wikipedia.org/wiki/Maidenhead_Locator_System
- http://w8bh.net/grid_squares.pdf
- https://www.qrz.com/gridmapper
- https://www.arrl.org/grid-squares
- https://www.karhukoti.com/maidenhead-grid-square-locator/
- https://www.hamradio.in/projects/grid-locator-system
- Conversion Between Geodetic and Grid Locator Systems - QST January 1989, pp. 29-30, 43 (Edmund T. Tyson, N5JTY)