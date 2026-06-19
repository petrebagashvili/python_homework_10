# სავარჯიშო 1
# import random
#
# maze = [
#     ["S", ".", "#", ".", "."],
#     ["#", ".", "#", ".", "#"],
#     [".", ".", ".", ".", "."],
#     ["#", "#", "#", ".", "#"],
#     [".", ".", ".", ".", "E"]
# ]
#
# start_row = 0
# start_col = 0
#
# visited = {(0, 0)}
#
#
# def shuffle_maze(maze, player_row, player_col, visited):
#     rows = len(maze)
#     cols = len(maze[0])
#
#     for r in range(rows):
#         for c in range(cols):
#             if (r, c) not in visited and maze[r][c] != "E":
#                 maze[r][c] = "#"
#
#     for r, c in visited:
#         if maze[r][c] != "S":
#             maze[r][c] = "."
#
#     r, c = player_row, player_col
#
#     while (r, c) != (rows - 1, cols - 1):
#
#         if maze[r][c] != "S":
#             maze[r][c] = "."
#
#         moves = []
#
#         if r < rows - 1:
#             moves.append((r + 1, c))
#
#         if c < cols - 1:
#             moves.append((r, c + 1))
#
#         r, c = random.choice(moves)
#
#         if maze[r][c] != "E":
#             maze[r][c] = "."

#     for r in range(rows):
#         for c in range(cols):
#
#             if  (r, c) in visited or (r, c) == (player_row, player_col) or maze[r][c] == "E" or maze[r][c] == "." or maze[r][c] == "S":
#                 continue
#
#             maze[r][c] = random.choice([".", "#"])
#
#
# while True:
#     row = start_row
#     col = start_col
#     visited = {(0, 0)}
#
#     print("თამაში დაიწყო!")
#
#     while True:
#
#         move = input("სად წახვალ? (მაღლა, დაბლა, მარცხნივ, მარჯვნივ): ")
#
#         new_row = row
#         new_col = col
#
#         if move == "მაღლა":
#             new_row -= 1
#         elif move == "დაბლა":
#             new_row += 1
#         elif move == "მარცხნივ":
#             new_col -= 1
#         elif move == "მარჯვნივ":
#             new_col += 1
#
#         if (
#             new_row < 0
#             or new_row >= len(maze)
#             or new_col < 0
#             or new_col >= len(maze[0])
#             or maze[new_row][new_col] == "#"
#         ):
#             print("არასწორი გზა! თამაში თავიდან იწყება.")
#             break
#
#         row = new_row
#         col = new_col
#
#         visited.add((row, col))
#
#         if maze[row][col] == "E":
#             print("შენ გაიარე ლაბირინთი!")
#             exit()
#
#         print("სწორად მიდიხარ!")
#
#         shuffle_maze(maze, row, col, visited)
#
#         print("\nლაბირინთი:")
#         for r in range(len(maze)):
#             line = []
#
#             for c in range(len(maze[0])):
#                 if (r, c) == (row, col):
#                     line.append("P")
#                 else:
#                     line.append(maze[r][c])
#
#             print(" ".join(line))


# სავარჯიშო 2
fighters = {
    "გიგანტი": {
        "hp": 200,
        "skills": {
            "მუშტი": 20,
            "ქვა": 30,
            "მიწის დარტყმა": 40
        }
    },

    "სწრაფი": {
        "hp": 120,
        "skills": {
            "ისარი": 25,
            "დარტყმა": 20,
            "ელვა": 35
        }
    },

    "მოქნილი": {
        "hp": 140,
        "skills": {
            "ხმალი": 25,
            "ნახტომი": 20,
            "კომბო": 30
        }
    },

    "აქილევსი": {
        "hp": 170,
        "skills": {
            "შუბი": 30,
            "ფარი": 20,
            "ლეგენდა": 40
        }
    },

    "პითონისტი": {
        "hp": 150,
        "skills": {
            "Bug": 20,
            "Loop": 30,
            "Python Power": 50
        }
    }
}
print("აირჩიე გმირი:")
for fighter in fighters:
    print(fighter)

p1_name = input("Player 1: ")
p2_name = input("Player 2: ")

p1_hp = fighters[p1_name]["hp"]
p2_hp = fighters[p2_name]["hp"]

turn = 1

while p1_hp > 0 and p2_hp > 0:

    if turn == 1:
        print("\nPlayer 1-ის სვლა")

        skills = fighters[p1_name]["skills"]

        for skill in skills:
            print(skill)

        choice = input("აირჩიე skill: ")

        damage = skills[choice]
        p2_hp -= damage

        if p2_hp < 0:
            p2_hp = 0

        print("Player 2 HP:", p2_hp)

        turn = 2

    else:
        print("\nPlayer 2-ის სვლა")

        skills = fighters[p2_name]["skills"]

        for skill in skills:
            print(skill)

        choice = input("აირჩიე skill: ")

        damage = skills[choice]
        p1_hp -= damage

        if p1_hp < 0:
            p1_hp = 0

        print("Player 1 HP:", p1_hp)

        turn = 1

if p1_hp > 0:
    print("Player 1 გაიმარჯვა!")
else:
    print("Player 2 გაიმარჯვა!")

# სავარჯიშო 3

from abc import ABC, abstractmethod


from abc import ABC, abstractmethod


class HaveMoon:
    def have_moon(self):
        print("მყავს მთვარე")


class Rotation:
    def rotate(self):
        print("ვბრუნავ მზის გარშემო")


class Earth(ABC):

    def __init__(self, population):
        self.__population = population  # Encapsulation

    def get_population(self):
        return self.__population

    @abstractmethod
    def info(self):
        pass


class Continent(Earth, HaveMoon):
    def info(self):  # Polymorphism
        print("მე ვარ კონტინენტი")


class Ocean(Earth, Rotation):
    def info(self):
        print("მე ვარ ოკეანე")


class Country(Earth, HaveMoon, Rotation):
    def info(self):
        print("მე ვარ ქვეყანა")


continent = Continent(1000000)
ocean = Ocean(0)
country = Country(4000000)

continent.info()
ocean.info()
country.info()

continent.have_moon()
country.have_moon()
country.rotate()

print(country.get_population())

continent = Continent(1000000)
ocean = Ocean(0)
country = Country(4000000)

continent.info()
ocean.info()
country.info()

continent.have_moon()
country.rotate()

print(country.get_population())

# სავარჯიშო 4

recipes = {
    ("ვაშლი", "წყალი"): "ვაშლის წვენი",
    ("ღამურა", "წყალი"): "ბნელი ელექსირი",
    ("ღამურა", "ბუმბული"): "მფრინავი წამალი",
    ("ღამურა", "ყვავილი"): "ღამის სურნელი",
    ("ვაშლი", "ყვავილი"): "ხილის სურნელი",
    ("ბუმბული", "წყალი"): "ქარის სასმელი",
    ("ბუმბული", "ვაშლი"): "ფრთიანი ვაშლი",
    ("ბუმბული", "ყვავილი"): "ფერიის ფხვნილი",
    ("ყვავილი", "წყალი"): "ყვავილის ჩაი",
    ("ღამურა", "ვაშლი"): "ჯადოსნური ნაყოფი"
}

item1 = input("პირველი ინგრედიენტი: ")
item2 = input("მეორე ინგრედიენტი: ")

key = tuple(sorted([item1, item2]))

found = False

for recipe in recipes:
    if sorted(recipe) == sorted(key):
        print("მიღებული ნივთი:", recipes[recipe])
        found = True
        break

if not found:
    print("ასეთი კომბინაცია არ არსებობს")

# სავარჯიშო 5

from abc import ABC, abstractmethod


class Transport(ABC):

    def __init__(self, fuel, speed, capacity):
        self.__fuel = fuel
        self.speed = speed
        self.capacity = capacity

    def get_fuel(self):
        return self.__fuel

    def set_fuel(self, amount):
        self.__fuel = amount

    @abstractmethod
    def move(self, distance):
        pass


class Car(Transport):

    def move(self, distance):
        fuel_used = distance * 0.1
        self.set_fuel(self.get_fuel() - fuel_used)

        print(
            f"მანქანამ გაიარა {distance} კმ, დარჩენილი საწვავი: {self.get_fuel()}"
        )


class Bus(Transport):

    def move(self, distance):
        fuel_used = distance * 0.2
        self.set_fuel(self.get_fuel() - fuel_used)

        print(
            f"ავტობუსმა გაიარა {distance} კმ, დარჩენილი საწვავი: {self.get_fuel()}"
        )


class Bike(Transport):

    def move(self, distance):
        fuel_used = distance * 0.05
        self.set_fuel(self.get_fuel() - fuel_used)

        print(
            f"ველოსიპედმა გაიარა {distance} კმ, დარჩენილი საწვავი: {self.get_fuel()}"
        )


car = Car(100, 180, 5)
bus = Bus(200, 120, 40)
bike = Bike(50, 40, 1)

car.move(50)
bus.move(50)
bike.move(50)