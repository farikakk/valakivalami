from itertools import combinations
import math


def hatoslotto():
    # csak a 996300 osztoit vizsgaljuk 1 es 45 kozott a gyorsasag miatt
    osztok = [i for i in range(1, 46) if 996300 % i == 0]
    for szamok in combinations(osztok, 6):
        if sum(szamok) == 90 and math.prod(szamok) == 996300:
            return szamok
    return None


def main():
    # nyeroszamok meghatarozasa es kiiratasa
    nyeroszamok = hatoslotto()
    print(nyeroszamok)


if __name__ == "__main__":
    main()