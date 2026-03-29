class Superhero:
    def __init__(self, name):
        self.name = name

    def use_power(self):
        print("This superhero has a special power!")


class FlyingHero(Superhero):
    def use_power(self):
        print(self.name + " is flying in the sky!")


class StrengthHero(Superhero):
    def use_power(self):
        print(self.name + " is lifting a heavy car!")


hero1 = FlyingHero("SkyMan")
hero2 = StrengthHero("PowerGirl")

hero1.use_power()
hero2.use_power()