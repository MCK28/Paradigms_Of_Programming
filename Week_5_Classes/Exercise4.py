class Pet:

    _allowed_species = ["Cat", "Dog", "Bird", "Fish"]

    def __init__(self, name, species):
        self._name = name
        if species in self._allowed_species:
            self._species = species
        else:
            raise ValueError(f"'{species}' is not an allowed species")

    def get_name(self):
        return self._name

    def get_species(self):
        return self._species

my_pet2 = Pet("Leto", "Cat")
print(f"My pet's name is {my_pet2.get_name()} and it is a {my_pet2.get_species()}.")

my_pet = Pet("Leto", "Budgie")
print(f"My pet's name is {my_pet.get_name()} and it is a {my_pet.get_species()}.")

