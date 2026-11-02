"""Daniel Liers
Z23716566"""
from testif import testif
def Cnk_m(n: int, k: int) -> int:
    
    if n < 0 or k < 0 or k > n:
        raise ValueError("Invalid values for n and k")

    memo = {}

    def Cnk(n: int, k: int) -> int:

    
        if k == 0 or k == n:
            return 1
        
        if (n, k) in memo:
            return memo[(n, k)]
        
        result = Cnk(n - 1, k - 1) + Cnk(n - 1, k)

        
        memo[(n, k)] = result

        return result


    return Cnk(n, k)


def test_Cnk_m() -> None:

    testif(Cnk_m(5, 2) == 10,
           "Test C(5, 2)")
    
    testif(Cnk_m(6, 3) == 20,
           "Test C(6, 3)")
    
    testif(Cnk_m(10, 4) == 210,
           "Test C(10, 4)")
    
    testif(Cnk_m(8, 0) == 1,
           "Test C(8, 0)")



def run_Cnk() -> None:

    print("\nBinomial Coefficient Examples:")

    print("C(5, 2) =", Cnk_m(5, 2))
    print("C(10, 5) =", Cnk_m(10, 5))
    print("C(15, 7) =", Cnk_m(15, 7))
    print("C(20, 10) =", Cnk_m(20, 10))



def main() -> None:

    print("Daniel Liers Z23716566")
    print("\nRunning Unit Tests:")
    test_Cnk_m()

    run_Cnk()


if __name__ == "__main__":
    main()
