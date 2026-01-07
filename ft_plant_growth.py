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


def ft_plant_growth():
    rose = Plants("Rose", 23, 10)
    orchid = Plants("Orchid", 10, 55)
    protea = Plants("Protea", 180, 100)
    plants = (rose, orchid, protea)
    day = 1

    while day <= 7:
        if day:
            for plant in plants:
                plant.age_up()
                plant.grow()
        for plant in plants:
            print(plant.get_info())

        print("== Day ==", day)
        day += 6


if __name__ == "__main__":
    ft_plant_growth()
