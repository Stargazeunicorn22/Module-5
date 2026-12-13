class Parrot:
    species = "bird"
    def __init__(self, name, age):
        self.name = name
        self.age = age

blu = Parrot("Blu", 10)
woo = Parrot("Woo", 15)

print(f"Blu is a {blu.species}")
print(f"Woo is also a {woo.__class__.species}")

print("Parrot 1 Name: ", blu.name)
print("Parrot 1 Age: ", blu.age)
print("Parrot 2 Name: ", woo.name)
print("Parrot 2 Age: ", woo.age)