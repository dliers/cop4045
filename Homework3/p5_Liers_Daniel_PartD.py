"""Daniel Liers
Z23716566"""
from testif import testif
def make_pairs(seq1: list, seq2: list, result: list = None) -> list:
    
    if result is None:
        result = []

    if len(seq1) == 0 or len(seq2) == 0:
        return result

    
    result.append((seq1[0], seq2[0]))

    return make_pairs(seq1[1:], seq2[1:], result)


def test_make_pairs() -> None:

    
    testif(make_pairs([1, 2, 3], [4, 5, 6]) ==
           [(1, 4), (2, 5), (3, 6)],
           "Test lists of equal length")
    
    testif(make_pairs([1, 2, 3], [4, 5]) ==
           [(1, 4), (2, 5)],
           "Test second list shorter")
    
    testif(make_pairs([1, 2], [4, 5, 6]) ==
           [(1, 4), (2, 5)],
           "Test first list shorter")
    
    testif(make_pairs([], [4, 5, 6]) == [],
           "Test first list empty")

    testif(make_pairs([1, 2, 3], []) == [],
           "Test second list empty")

def main() -> None:

    print("Daniel Liers Z23716566")
    print("\nRunning Unit Tests:")
    test_make_pairs()

    
    print("\nAdditional Examples:")

    print(make_pairs([1, 2, 3], [4, 5, 6]))
    print(make_pairs([1, 2, 3], [4, 5]))
    print(make_pairs([1, 2, 3], [4, 5, 6, 7, 8, 9]))
    print(make_pairs([], [4, 5, 6]))
    print(make_pairs([1, 2, 3], [4]))
    print(make_pairs([1, 2, 3], []))


if __name__ == "__main__":
    main()
