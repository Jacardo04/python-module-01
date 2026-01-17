class Plants:
    def __init__(self, name, height, age):
        self.name = name
        self.height = height
        self.age = age

    def grow(self):
        self.height += 1.4

    def age_up(self):
        self.age += 7

    def get_info(self):
        return f"{self.name}: {self.height} cm, {self.age} days old"


def ft_plant_factory():
    plant_data = [
     ("Rose", 23, 10),
     ("Orchid", 10, 55),
     ("Protea", 180, 100),
     ("Sunflower", 100, 40),
     ("cherryblossom", 60, 23),
    ]
    plants = []
    for name, height, age in plant_data:
        plant = Plants(name, height, age)
        plants.append(plant)
    print("Plant Factory Output")
    for plant in plants:
        print(plant.get_info())
    print(f"\nTotal plants created: {len(plants)}",)


if __name__ == "__main__":
    ft_plant_factory()
