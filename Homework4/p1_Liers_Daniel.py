"Daniel Liers"
"Z23716566"
# Problem 1: Random Number Generator
# Part A
class RndSeq:
    def __init__(self, x0, n):
        self.x = x0
        self.n = n
        self.count = 0
    def __iter__(self):
        return self
    def __next__(self):
        if self.n >= 0 and self.count >= self.n:
            raise StopIteration

        m = 2 ** 32
        a = 22695477
        c = 1

        self.x = (a * self.x + c) % m
        self.count += 1

        return self.x
# Part B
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

def main():
    rnd = RndSeq(2, 10)

    print("RndSeq class:")
    print([i for i in rnd])

    print("Generator:")
    print([i for i in rnd_gen(2, 10)])
    print("Daniel Liers Z23716566")

if __name__ == "__main__":
    main()
