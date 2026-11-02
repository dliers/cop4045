"""Daniel Liers
Z23716566"""
from testif import testif
class NVector:
    
    def __init__(self, *args: object) -> None:
        

        if len(args) == 1:
            self.elements = list(args[0])
        else:
            self.elements = list(args)

    def __len__(self) -> int:
        
        return len(self.elements)

    def __getitem__(self, index: int) -> int | float:
        
        return self.elements[index]

    def __setitem__(self, index: int, value: int | float) -> None:
        
        self.elements[index] = value

    def __str__(self) -> str:
        
        return str(self.elements)

    def __eq__(self, other: object) -> bool:
        

        if not isinstance(other, NVector):
            return False

        if len(self) != len(other):
            return False

        for index in range(len(self)):
            if self[index] != other[index]:
                return False

        return True

    def __ne__(self, other: object) -> bool:
        
        return not self.__eq__(other)

    def __add__(self, other: object) -> "NVector":
        
        new_elements = []

        if isinstance(other, NVector):
            if len(self) != len(other):
                raise ValueError("Vectors must have the same length")

            for index in range(len(self)):
                new_elements.append(self[index] + other[index])

        elif isinstance(other, (int, float)):
            for element in self.elements:
                new_elements.append(element + other)

        else:
            raise TypeError("Can only add a number or another NVector")

        return NVector(new_elements)

    def __radd__(self, other: object) -> "NVector":
        

        return self.__add__(other)

    def __mul__(self, other: object) -> int | float:
        

        total = 0

        if isinstance(other, NVector):
            if len(self) != len(other):
                raise ValueError("Vectors must have the same length")

            for index in range(len(self)):
                total = total + self[index] * other[index]

        elif isinstance(other, (int, float)):
            for element in self.elements:
                total = total + element * other

        else:
            raise TypeError("Can only multiply by a number or another NVector")

        return total

    def __rmul__(self, other: object) -> int | float:

        return self.__mul__(other)

    @classmethod
    def zeros(cls, n: int) -> "NVector":
        

        elements = []

        for index in range(n):
            elements.append(0)

        return cls(elements)


def main() -> None:
    """Test the NVector methods from Parts A through J."""
    print("Daniel Liers Z23716566")
    
    v1 = NVector([3, 0, 1, -1])

    testif(v1.elements == [3, 0, 1, -1],
           "Constructor with list",
           "List constructor success",
           "List constructor failed")

    
    v2 = NVector((3, 0, 1, -1))

    testif(v2.elements == [3, 0, 1, -1],
           "Constructor with tuple",
           "Tuple constructor success",
           "Tuple constructor failed")

    
    v3 = NVector(3, 0, 1, -1)

    testif(v3.elements == [3, 0, 1, -1],
           "Constructor with multiple arguments",
           "Multiple arguments success",
           "Multiple arguments failed")

    
    testif(len(v1) == 4,
           "Length method",
           "Length success",
           "Length failed")

    
    testif(v1[1] == 0 and v1[-2] == 1,
           "__getitem__",
           "Indexing success",
           "Indexing failed")

    
    v1[2] = 5

    testif(v1.elements == [3, 0, 5, -1],
           "__setitem__",
           "Indexed assignment success",
           "Indexed assignment failed")

    
    testif(str(v1) == "[3, 0, 5, -1]",
           "__str__",
           "String representation success",
           "String representation failed")

    
    v4 = NVector(3, 0, 5, -1)
    v5 = NVector(3, 0, 1, -1)

    testif(v1 == v4,
           "__eq__",
           "Equality success",
           "Equality failed")

    
    testif(v1 != v5,
           "__ne__",
           "Inequality success",
           "Inequality failed")

    
    testif(v1 != [3, 0, 5, -1],
           "NVector compared to list",
           "Different object types handled correctly",
           "Object type comparison failed")

    
    v6 = NVector(3, 0, 1, -1)
    v7 = NVector(1, 2, 3, 4)

    testif(v6 + v7 == NVector(4, 2, 4, 3),
           "__add__ with NVectors",
           "Vector addition success",
           "Vector addition failed")

    
    testif(v6 + 10 == NVector(13, 10, 11, 9),
           "__add__ with number",
           "Number addition success",
           "Number addition failed")

    
    testif(10 + v6 == NVector(13, 10, 11, 9),
           "__radd__",
           "Reflected addition success",
           "Reflected addition failed")

    
    testif(v6 * v7 == 2,
           "__mul__ with NVectors",
           "Vector multiplication success",
           "Vector multiplication failed")

    
    testif(v6 * 2 == 6,
           "__mul__ with number",
           "Number multiplication success",
           "Number multiplication failed")

    
    testif(2 * v6 == 6,
           "__rmul__",
           "Reflected multiplication success",
           "Reflected multiplication failed")

   
    v8 = NVector.zeros(4)

    testif(v8 == NVector(0, 0, 0, 0),
           "zeros",
           "Zeros method success",
           "Zeros method failed")


if __name__ == "__main__":
    main()
