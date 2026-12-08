"Daniel Liers"
"Z23716566"
# Problem 2: Functional Programming
from itertools import islice, filterfalse
from functools import reduce

# Generator from Problem 1
def rnd_gen(x0, n):
    x = x0
    count = 0
    m = 2 ** 32
    a = 22695477
    c = 1

    while n < 0 or count < n:
        x = (a * x + c) % m
        count += 1
        yield x

# Part A: Generate an infinite sequence of tuples
def gen_rndtup(m):
    rnd = rnd_gen(1, -1)

    while True:
        a = next(rnd) % m
        b = next(rnd) % m

        if a > b:
            a, b = b, a

        yield (a, b)

def main():

    # Part B: Display the first 8 tuples where a + b >= 6
    print("Part B:")
    tuples_b = list(islice(
        filterfalse(lambda t: t[0] + t[1] < 6, gen_rndtup(10)),
        8
    ))
    print(tuples_b)

    # Part C: Display the first 8 tuples where 0 <= a <= b <= 100
    print("Part C:")
    rnd_a = (x % 101 for x in rnd_gen(1, -1))
    rnd_b = (x % 101 for x in rnd_gen(2, -1))

    tuples_c = islice(
        ((a, b) for a, b in zip(rnd_a, rnd_b) if a <= b),
        8
    )

    for pair in tuples_c:
        print(pair)

    # Part D: Display the first 10 random numbers divisible by 13
    print("Part D:")
    numbers = map(lambda x: x % 101, rnd_gen(1, -1))
    divisible_by_13 = filter(lambda x: x % 13 == 0, numbers)
    print(list(islice(divisible_by_13, 10)))

    # Part E: Add the first 10 tuples where a + b >= 5
    print("Part E:")
    tuples = filter(lambda t: t[0] + t[1] >= 5, gen_rndtup(10))
    first_ten = islice(
        map(lambda t: (t[0], t[1]), tuples),
        10
    )

    total = reduce(
        lambda x, y: (x[0] + y[0], x[1] + y[1]),
        first_ten
    )
    print(total)
    print("Daniel Liers Z23716566")

if __name__ == "__main__":
    main()
