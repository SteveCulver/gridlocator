class GridLocator():
    def __init__(self, locator):
        if locator is None or not isinstance(locator, str):
            raise TypeError("locator must be a string")
        if locator == "":
            raise ValueError("locator must have a value")
        if len(locator) % 2 != 0:
            raise ValueError("locator must contain an even number of characters")

        # Change everything to upper, to make it easier to manage
        self.locator = locator.upper()

    def __repr__(self):
        return f"GridLocator({self.locator})"
    
    def __eq__(self, other):
        if not isinstance(other, GridLocator):
            return NotImplemented
        
        return self.locator == other.locator
