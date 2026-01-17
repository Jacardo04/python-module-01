class Plants:
    def __init__(self, name, height, age):
        """ class creation with name height and age"""
        self.name = name
        self.height = height
        self.age = age


def ft_garden_data():
    """this function just prints the plants created"""
    rose = Plants("Rose:", "23cm,", "10 Days old")
    orchid = Plants("Orchid:", "10cm,", "55 Days old")
    protea = Plants("Protea:", "180cm,", "100 Days old")
    print(rose.name, rose.height, rose.age)
    print(orchid.name, orchid.height, orchid.age)
    print(protea.name, protea.height, protea.age)


if __name__ == "__main__":
    print('hi')
    ft_garden_data()
