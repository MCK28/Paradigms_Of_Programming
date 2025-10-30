class Pet:

    _allowed_species = ["Cat", "Dog", "Bird", "Fish"]

    def __init__(self, name, species):
        self._name = name
        if species in self._allowed_species:
            self._species = species
        else:
            raise ValueError(f"'{species}' is not an allowed species")

    @property
    def name(self):
        return self._name

    @property
    def species(self):
        return self._species

    @species.setter
    def species(self, species):
        if species in self._allowed_species:
            self._species = species
        else:
            raise ValueError(f"'{species}' is not an allowed species")

my_pet2 = Pet("Leto", "Cat")
print(f"My pet's name is {my_pet2.name} and it is a {my_pet2.species}.")

my_pet2.species = "Bird"
print(f"My pet's name is {my_pet2.name} and it is a {my_pet2.species}.")

my_pet2.species = "Panda"
print(f"My pet's name is {my_pet2.name} and it is a {my_pet2.species}.")