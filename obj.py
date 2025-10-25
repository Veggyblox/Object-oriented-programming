class Dog:
    # one class variable
    species = "Canis familiaris"

    # simple breed traits database (could be extended)
    _breed_traits = {
        "Labrador": {"size": "Large", "temperament": "Friendly, active"},
        "Beagle": {"size": "Medium", "temperament": "Curious, merry"},
        "Chihuahua": {"size": "Small", "temperament": "Lively, bold"},
        "German Shepherd": {"size": "Large", "temperament": "Loyal, intelligent"},
    }

    def __init__(self, breed: str, age: int):
        # two instance variables
        self.breed = breed
        self.age = age

    def traits(self):
        return self._breed_traits.get(self.breed, {"size": "Unknown", "temperament": "Unknown"})

    def compare(self, other: "Dog") -> str:
        """Return a short description of differences between self and other."""
        if not isinstance(other, Dog):
            return "Can only compare with another Dog."

        lines = [
            f"Comparing dogs (both species: {Dog.species}):",
            f"- Dog A: breed={self.breed}, age={self.age}",
            f"- Dog B: breed={other.breed}, age={other.age}",
        ]

        if self.breed != other.breed:
            t1, t2 = self.traits(), other.traits()
            lines.append(f"- Breeds differ: {self.breed} vs {other.breed}")
            lines.append(f"  - {self.breed} -> size: {t1['size']}, temperament: {t1['temperament']}")
            lines.append(f"  - {other.breed} -> size: {t2['size']}, temperament: {t2['temperament']}")
        else:
            lines.append("- Same breed.")

        if self.age != other.age:
            lines.append(f"- Age difference: {abs(self.age - other.age)} year(s)")
        else:
            lines.append("- Same age.")

        return "\n".join(lines)


if __name__ == "__main__":
    dog1 = Dog("Labrador", 3)
    dog2 = Dog("Beagle", 2)

    print(dog1.compare(dog2))
