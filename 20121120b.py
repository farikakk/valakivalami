def main():
    while True:
        try:
            szam1 = float(input("1. szam: "))
            szam2 = float(input("2. szam: "))
            result = szam1 / szam2
            print("Az osztas eredmenye: {0:.2f}".format(result))
            print("-" * 10)
        except ValueError:
            # ha nem szamot adott meg a felhasznalo
            print("hiba: kerlek, ervenyes szamokat adj meg!")
        except ZeroDivisionError:
            # ha a masodik szam nulla
            print("hiba: nullaval nem lehet osztani!")
        except (KeyboardInterrupt, EOFError):
            # kilepes ctrl+c vagy ctrl+d eseten hibauzenet nelkul
            print()
            break


if __name__ == "__main__":
    main()
