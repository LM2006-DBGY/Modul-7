cars = []

while True:
    print("\n1. Visa bilar")
    print("2. Lägg till bil")
    print("3. Ta bort bil")
    print("4. Ändra bil")
    print("5. Avsluta")

    choice = input("Välj ett alternativ: ")

    if choice == "1":
        if len(cars) == 0:
            print("Inga bilar finns.")
        else:
            for i in range(len(cars)):
                print("\nBil", i)
                print("Märke:", cars[i]["märke"])
                print("Modell:", cars[i]["modell"])
                print("Årsmodell:", cars[i]["årsmodell"])
                print("Färg:", cars[i]["färg"])

    elif choice == "2":
        märke = input("Skriv märke: ")
        modell = input("Skriv modell: ")
        årsmodell = int(input("Skriv årsmodell: "))
        färg = input("Skriv färg: ")

        car = {
            "märke": märke,
            "modell": modell,
            "årsmodell": årsmodell,
            "färg": färg
        }

        cars.append(car)
        print("Bil tillagd!")

    elif choice == "3":
        index = int(input("Vilken bil vill du ta bort? (nummer): "))
        cars.pop(index)
        print("Bil borttagen!")

    elif choice == "4":
        index = int(input("Vilken bil vill du ändra? (nummer): "))

        cars[index]["märke"] = input("Nytt märke: ")
        cars[index]["modell"] = input("Ny modell: ")
        cars[index]["årsmodell"] = int(input("Ny årsmodell: "))
        cars[index]["färg"] = input("Ny färg: ")

        print("Bil ändrad!")

    elif choice == "5":
        print("Programmet avslutas.")
        break

    else:
        print("Fel val, försök igen.")
