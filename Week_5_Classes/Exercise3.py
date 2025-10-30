class Pet:

    def __init__(self, name, species):
        self._name = name
        self._species = species

    def get_name(self):
        return self._name

    def get_species(self):
        return self._species

my_pet = Pet("Leto", "Budgie")
print(f"My pet's name is {my_pet.get_name()} and it is a {my_pet.get_species()}.")