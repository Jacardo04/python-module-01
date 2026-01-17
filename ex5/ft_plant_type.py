class Plants:
    def __init__(self, name, height, age):
        """ class creation with name height and age"""
        self.name = name
        self.height = height
        self.age = age


class Flowers(Plants):
    def __init__(self, name, height, age, colour):
        """flowers subclass"""
        super.__init__(self, name, height, age)
        self.colour = colour
        self.is_blooming = False

        def bloom(self):
            """Blooming function"""
            print(f"the {self.colour} {self.name} blooming beautifully!")

        def get_info(self):
            """gets infor and relays"""
            info = f"{self.name} (Flower): {self.height}cm, "
            info += f"{self.age} days, {self.colour} colour"
            return info


class Tree(Plants):
    '''tree subclass'''
    def __init__(self, name, height, age, trunk_diameter):
        super().__init__(name, height, age)
        self.trunk_diameter = trunk_diameter

    def shade(self, multiplier=4):
        """Calculates the shaded area"""
        canopy_diamater = self.trunk_diameter * multiplier
        radius = canopy_diamater / 2
        res = 3.14 * radius ** 2
        print(f"{self.name} provides {res(self): .2f} sqaure meters of shade")
    

class Vegetable(Plants):
    '''vegetablele subclass'''
    def __init__(self, name, height, age, harvest_season, nutritional_value):
        super().__init__(name, height, age)
        self.harvest_season = harvest_season
        self.nutritional_value = nutritional_value
