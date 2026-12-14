class Dog:
    animal = "Dog"

    def __init__(self, breed, colour):
        self.breed = breed
        self.colour = colour

dog1 = Dog("Golden Retriever", "Golden")
dog2 = Dog("German Shepherd", "Black and Tan")

print(dog1.animal, "- Breed:", dog1.breed, "| Colour:", dog1.colour)
print(dog2.animal, "- Breed:", dog2.breed, "| Colour:", dog2.colour)
