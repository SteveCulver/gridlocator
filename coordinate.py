import numbers

class Coordinate():
    def __init__(self, lat, long):

        if not isinstance(lat, numbers.Real):
            raise TypeError("lat must be a number")
        
        if not isinstance(long, numbers.Real):
            raise TypeError("long must be a number")
        
        if not (lat >= -90 and lat <= 90):
            raise ValueError("lat must be between -90d and 90d")
        
        if not (long >= -180 and long <= 180):
            raise ValueError("long must be between -180d and 180d")

        self.lat = lat
        self.long = long

    def __repr__(self):
        return f"Coordinate({self.lat}, {self.long})"
    
    def __eq__(self, other):
        if not isinstance(other, Coordinate):
            return NotImplemented
        
        return self.lat == other.lat and self.long == other.long