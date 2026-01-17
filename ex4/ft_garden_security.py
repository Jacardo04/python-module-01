class SecurePlant:
    def __init__(self, name, height, age):
        '''class list of plants with height and age + security functions'''
        self.name = name
        self.height = 0
        self.age = 0
        self._height = 0
        self._age = 0
        print("=== Garden Security System ===")
        print(f"Plant created: {self.name}")
        self.set_height(height)
        self.set_age(age)

    def grow(self):
        self._height += 1.4

    def age_up(self):
        self._age += 7

    def set_height(self, height):
        if height < 0:
            print(f"Invalid operation attempted: height {height}cm [REJECTED]")
            print("security: Negative height rejected")
        else:
            self._height = height
            print(f"Height updated: {self._height}cm [OK]")

    def set_age(self, age):
        if age < 0:
            print(f"Invalid operation attempted: age {age}cm [REJECTED]")
            print("security: Negative age rejected")
        else:
            self._age = age
            print(f"Age updated: {self._age} days [OK]")

    def get_height(self):
        return self._height

    def get_age(self):
        return self._age

    def get_info(self):
        return f"{self.name}: {self._height} cm, {self._age} days old"


if __name__ == "__main__":
    rose = SecurePlant("Rose", 21, 30) 
    rose.set_height(-5)              
    print(f"Current plant: {rose.get_info()}")
