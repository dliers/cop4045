"""Daniel Liers
Z23716566"""
import random
import matplotlib.pyplot as plt

class Island(object):

    def __init__(self, n: int, prey_count: int = 0,
                 predator_count: int = 0,
                 count_humans: int = 0) -> None:
        

        if n <= 0 or min(prey_count, predator_count, count_humans) < 0:
            raise ValueError("Invalid island size or animal count")

        if prey_count + predator_count + count_humans > n * n:
            raise ValueError("Too many animals for the island")

        self.grid_size = n
        self.grid: list[list[Animal | int]] = []

        for i in range(n):
            row = [0] * n
            self.grid.append(row)

        self.init_animals(prey_count, predator_count, count_humans)

    def init_animals(self, prey_count: int,
                     predator_count: int,
                     count_humans: int) -> None:

        count = 0

        while count < prey_count:
            x = random.randint(0, self.grid_size - 1)
            y = random.randint(0, self.grid_size - 1)

            if not self.animal(x, y):
                new_prey = Prey(island=self, x=x, y=y)
                count += 1
                self.register(new_prey)

        count = 0

        while count < predator_count:
            x = random.randint(0, self.grid_size - 1)
            y = random.randint(0, self.grid_size - 1)

            if not self.animal(x, y):
                new_predator = Predator(island=self, x=x, y=y)
                count += 1
                self.register(new_predator)

        count = 0

        
        while count < count_humans:
            x = random.randint(0, self.grid_size - 1)
            y = random.randint(0, self.grid_size - 1)

            if not self.animal(x, y):
                new_human = Human(island=self, x=x, y=y)
                count += 1
                self.register(new_human)

    def clear_all_moved_flags(self) -> None:

        for x in range(self.grid_size):
            for y in range(self.grid_size):
                if self.grid[x][y]:
                    self.grid[x][y].clear_moved_flag()

    def size(self) -> int:

        return self.grid_size

    def register(self, animal: "Animal") -> None:

        x = animal.x
        y = animal.y

        self.grid[x][y] = animal

    def remove(self, animal: "Animal") -> None:

        x = animal.x
        y = animal.y

        if self.grid[x][y] is animal:
            self.grid[x][y] = 0

    def animal(self, x: int, y: int) -> "Animal | int":

        if 0 <= x < self.grid_size and 0 <= y < self.grid_size:
            return self.grid[x][y]
        else:
            return -1

    def __str__(self) -> str:

        s = ""

        for j in range(self.grid_size - 1, -1, -1):
            for i in range(self.grid_size):

                if not self.grid[i][j]:
                    s += "{:<2s}".format("." + "  ")
                else:
                    s += "{:<2s}".format(
                        str(self.grid[i][j]) + "  "
                    )

            s += "\n"

        return s

    def count_prey(self) -> int:

        count = 0

        for x in range(self.grid_size):
            for y in range(self.grid_size):
                animal = self.animal(x, y)

                if isinstance(animal, Prey):
                    count += 1

        return count

    def count_predators(self) -> int:

        count = 0

        for x in range(self.grid_size):
            for y in range(self.grid_size):
                animal = self.animal(x, y)

                if isinstance(animal, Predator):
                    count += 1

        return count

    def count_humans(self) -> int:

        count = 0

        for x in range(self.grid_size):
            for y in range(self.grid_size):
                animal = self.animal(x, y)

                if isinstance(animal, Human):
                    count += 1

        return count


class Animal(object):

    def __init__(self, island: Island, x: int = 0,
                 y: int = 0, s: str = "A") -> None:

        self.island = island
        self.name = s
        self.x = x
        self.y = y
        self.moved = False

    def position(self) -> tuple[int, int]:

        return self.x, self.y

    def __str__(self) -> str:

        return self.name

    def check_grid(self, type_looking_for: type = int) -> tuple[int, int] | int:
        

        offset = [
            (-1, 1), (0, 1), (1, 1),
            (-1, 0), (1, 0),
            (-1, -1), (0, -1), (1, -1)
        ]

        result = 0

        for i in range(len(offset)):
            x = self.x + offset[i][0]
            y = self.y + offset[i][1]

            if not 0 <= x < self.island.size() or \
               not 0 <= y < self.island.size():
                continue

            if type(self.island.animal(x, y)) == type_looking_for:
                result = (x, y)
                break

        return result

    def move(self) -> None:

        if not self.moved:
            location = self.check_grid(int)

            if location:
                self.island.remove(self)

                self.x = location[0]
                self.y = location[1]

                self.island.register(self)
                self.moved = True

    def breed(self) -> None:
        

        if self.breed_clock <= 0:
            location = self.check_grid(int)

            if location:
                self.breed_clock = self.breed_time

                the_class = self.__class__

                new_animal = the_class(
                    self.island,
                    x=location[0],
                    y=location[1]
                )

                self.island.register(new_animal)

    def clear_moved_flag(self) -> None:

        self.moved = False


class Prey(Animal):

    breed_time: int = 3

    def __init__(self, island: Island, x: int = 0,
                 y: int = 0, s: str = "O") -> None:

        super().__init__(island, x, y, s)

        self.breed_clock = self.breed_time

    def clock_tick(self) -> None:

        self.breed_clock -= 1


class Predator(Animal):

    breed_time: int = 6
    starve_time: int = 3

    def __init__(self, island: Island, x: int = 0,
                 y: int = 0, s: str = "X") -> None:

        super().__init__(island, x, y, s)

        self.starve_clock = self.starve_time
        self.breed_clock = self.breed_time

    def clock_tick(self) -> None:
        

        self.breed_clock -= 1
        self.starve_clock -= 1

        if self.starve_clock <= 0:
            self.island.remove(self)

    def eat(self) -> None:
        

        if not self.moved:
            location = self.check_grid(Prey)

            if location:
                self.island.remove(
                    self.island.animal(location[0], location[1])
                )

                self.island.remove(self)

                self.x = location[0]
                self.y = location[1]

                self.island.register(self)

                self.starve_clock = self.starve_time
                self.moved = True


class Human(Animal):

    hunt_time: int = 2
    starve_time: int = 6
    breed_time: int = 8

    def __init__(self, island: Island, x: int = 0,
                 y: int = 0, s: str = "H") -> None:
        

        super().__init__(island, x, y, s)

        self.hunt_clock = self.hunt_time
        self.starve_clock = self.starve_time
        self.breed_clock = self.breed_time

    def hunt(self) -> None:
        

        if not self.moved and self.hunt_clock <= 0:
            location = self.check_grid(Predator)

            if location:
                self.island.remove(
                    self.island.animal(location[0], location[1])
                )

                self.island.remove(self)

                self.x = location[0]
                self.y = location[1]

                self.island.register(self)

                self.starve_clock = self.starve_time
                self.moved = True

    def clock_tick(self) -> None:
        

        self.breed_clock -= 1
        self.starve_clock -= 1
        self.hunt_clock -= 1

        
        if self.hunt_clock <= 0:
            self.hunt_clock = self.hunt_time

        if self.starve_clock <= 0:
            self.island.remove(self)


def main(predator_breed_time: int = 6,
         predator_starve_time: int = 3,
         initial_predators: int = 10,
         prey_breed_time: int = 3,
         initial_prey: int = 50,
         size: int = 10,
         ticks: int = 1000,
         human_hunt_time: int = 2,
         human_starve_time: int = 6,
         human_breed_time: int = 8,
         initial_humans: int = 5) -> None:
    
    print("Daniel Liers Z23716566")

    
    Predator.breed_time = predator_breed_time
    Predator.starve_time = predator_starve_time
    Prey.breed_time = prey_breed_time

    Human.hunt_time = human_hunt_time
    Human.starve_time = human_starve_time
    Human.breed_time = human_breed_time

    
    if min(predator_breed_time, predator_starve_time,
           prey_breed_time, human_hunt_time,
           human_starve_time, human_breed_time) <= 0:
        raise ValueError("Time periods must be positive")

    
    predator_list = []
    prey_list = []
    human_list = []
    time_list = []

    
    isle = Island(size, initial_prey,
                  initial_predators, initial_humans)

    
    print("\nInitial Island:")
    print(isle)


    prey_list.append(isle.count_prey())
    predator_list.append(isle.count_predators())
    human_list.append(isle.count_humans())
    time_list.append(0)

    stable_ticks = 0

    
    for i in range(min(ticks, 1000)):

        isle.clear_all_moved_flags()

        
        animals = []

        for x in range(size):
            for y in range(size):
                animal = isle.animal(x, y)

                if isinstance(animal, Animal):
                    animals.append(animal)

        
        for animal in animals:

            
            if isle.animal(animal.x, animal.y) is not animal:
                continue

            if isinstance(animal, Predator):
                animal.eat()

            if isinstance(animal, Human):
                animal.hunt()

            animal.move()
            animal.breed()
            animal.clock_tick()

        
        prey_count = isle.count_prey()
        predator_count = isle.count_predators()
        human_count = isle.count_humans()

        prey_list.append(prey_count)
        predator_list.append(predator_count)
        human_list.append(human_count)
        time_list.append(i + 1)

        
        if (i + 1) % 10 == 0:
            print("Tick:", i + 1,
                  "Prey:", prey_count,
                  "Predators:", predator_count,
                  "Humans:", human_count)

        
        if (prey_count == prey_list[-2] and
                predator_count == predator_list[-2] and
                human_count == human_list[-2]):
            stable_ticks += 1
        else:
            stable_ticks = 0

        
        if stable_ticks >= 20:
            print("All three populations have remained constant.")
            break

    print("\nFinal Island:")
    print(isle)

    
    print("Final Time:", time_list[-1])
    print("Final Prey:", prey_list[-1])
    print("Final Predators:", predator_list[-1])
    print("Final Humans:", human_list[-1])

    
    plt.plot(time_list, prey_list, label="Prey")
    plt.plot(time_list, predator_list, label="Predators")
    plt.plot(time_list, human_list, label="Humans")

    plt.xlabel("Time (ticks)")
    plt.ylabel("Population")
    plt.title("Prey, Predator, and Human Populations")

    plt.legend()
    plt.show()


if __name__ == "__main__":
    main()
