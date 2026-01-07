class Plants:
    def __init__(self, name, height, age):
        self.name = name
        self.height = height
        self.age = age


def ft_garden_data():
    rose = Plants("Rose:", "23cm,", "10 Days old")
    orchid = Plants("Orchid:", "10cm,", "55 Days old")
    protea = Plants("Protea:", "180cm,", "100 Days old")
    print(rose.name, rose.height, rose.age)
    print(orchid.name, orchid.height, orchid.age)
    print(protea.name, protea.height, protea.age)


if __name__ == "__main__":
    ft_garden_data
