"""Daniel Liers
Z23716566"""
from testif import testif

def ed_read(filename: str, from_pos: int = 0, to: int = -1) -> str:
    

    if from_pos < 0 or (to != -1 and to < from_pos):
        raise ValueError("Invalid starting or ending position")

    with open(filename, "r", encoding="utf-8") as file:
        text = file.read()

    if to > len(text):
        raise IndexError("Ending position exceeds file length")

    if from_pos > len(text):
        raise IndexError("Starting position exceeds file length")

    if to == -1:
        return text[from_pos:]

    return text[from_pos:to]


def ed_find(filename: str, search_str: str) -> list[int]:
    

    if search_str == "":
        raise ValueError("Search string cannot be empty")

    with open(filename, "r", encoding="utf-8") as file:
        text = file.read()

    positions = []
    start = 0

    while True:
        index = text.find(search_str, start)

        if index == -1:
            break

        positions.append(index)
        start = index + len(search_str)

    return positions


def ed_replace(filename: str, search_str: str,
               replace_with: str, occurrence: int = -1) -> int:
    

    if search_str == "":
        raise ValueError("Search string cannot be empty")

    if occurrence < -1:
        raise ValueError("Invalid occurrence number")

    with open(filename, "r", encoding="utf-8") as file:
        text = file.read()

   
    if occurrence == -1:
        count = text.count(search_str)

        if count > 0:
            new_text = text.replace(search_str, replace_with)

            with open(filename, "w", encoding="utf-8") as file:
                file.write(new_text)

        return count

    
    positions = []
    start = 0

    while True:
        index = text.find(search_str, start)

        if index == -1:
            break

        positions.append(index)
        start = index + len(search_str)

    
    if occurrence >= len(positions):
        return 0

    index = positions[occurrence]

    
    new_text = (text[:index] + replace_with +
                text[index + len(search_str):])

    with open(filename, "w", encoding="utf-8") as file:
        file.write(new_text)

    return 1


def ed_append(filename: str, string: str) -> int:
    

    with open(filename, "a", encoding="utf-8") as file:
        file.write(string)

    return len(string)


def test_ed_find() -> None:
    

    filename = "test_find.txt"

    with open(filename, "w", encoding="utf-8") as file:
        file.write("01234567890123456789")

    testif(ed_find(filename, "345") == [3, 13],
           "Find two occurrences")

    testif(ed_find(filename, "356") == [],
           "Find missing string")

    testif(ed_find(filename, "012") == [0, 10],
           "Find first character")

    testif(ed_find(filename, "01234567890123456789") == [0],
           "Find entire file")


def test_ed_replace() -> None:

    filename = "test_replace.txt"

    with open(filename, "w", encoding="utf-8") as file:
        file.write("01234567890123456789")

    
    count = ed_replace(filename, "345", "ABCDE", 1)

    testif(count == 1,
           "Replace second occurrence count")

    testif(ed_read(filename) == "0123456789012ABCDE6789",
           "Replace second occurrence content")

   
    with open(filename, "w", encoding="utf-8") as file:
        file.write("01234567890123456789")

    
    count = ed_replace(filename, "345", "ABCDE")

    testif(count == 2,
           "Replace all occurrences count")

    testif(ed_read(filename) == "012ABCDE6789012ABCDE6789",
           "Replace all occurrences content")

    
    count = ed_replace(filename, "345", "XYZ", 5)

    testif(count == 0,
           "Replace nonexistent occurrence")


    count = ed_replace(filename, "HELLO", "XYZ")

    testif(count == 0,
           "Replace missing string")


def main() -> None:

    print("Daniel Liers Z23716566")
    

    filename = "file1.txt"

    
    with open(filename, "w", encoding="utf-8") as file:
        file.write("")

    
    print("\nAppending text:")
    print("Characters written:", ed_append(filename, "0123456789"))
    print("Characters written:", ed_append(filename, "0123456789"))

    
    print("\nReading text:")
    print("Full file:", ed_read(filename))
    print("Positions 3 to 9:", ed_read(filename, 3, 9))
    print("Position 3 to end:", ed_read(filename, 3))

    
    print("\nFinding text:")
    print("Find 345:", ed_find(filename, "345"))
    print("Find 356:", ed_find(filename, "356"))

    
    print("\nReplacing second occurrence:")
    print("Replacements:", ed_replace(filename, "345", "ABCDE", 1))
    print("Updated file:", ed_read(filename))

    
    with open(filename, "w", encoding="utf-8") as file:
        file.write("01234567890123456789")

    print("\nReplacing all occurrences:")
    print("Replacements:", ed_replace(filename, "345", "ABCDE"))
    print("Updated file:", ed_read(filename))

    print("\nTesting ed_find:")
    test_ed_find()

    print("\nTesting ed_replace:")
    test_ed_replace()


if __name__ == "__main__":
    main()
