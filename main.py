from baze import BazaDanych
from tabulate import tabulate

baza = BazaDanych()

def menu():
    while True:
        print("\n=== MENU ===")
        print("1. Dodaj osobę")
        print("2. Pokaż wszystkie osoby")
        print("3. Szukaj osoby")
        print("4. Edytuj osobę")
        print("5. Edytuj wybraną kolumne")
        print("6. Usuń osobę")
        print("7. Eksport do TXT")
        print("8. Eksport do JSON")
        print("9. Wyjście")

        wybor = input("Wybierz opcję: ")

        if wybor == '1':
            imie = input("Imię: ")
            nazwisko = input("Nazwisko: ")
            wiek = int(input("Wiek: "))
            miasto = input("Miasto: ")
            email = input("Email: ")
            baza.dodaj_osobe(imie, nazwisko, wiek, miasto, email)
            print("Dodano osobę!")

        elif wybor == '2':
            osoby = baza.pobierz_osoby()
            if not osoby:
                print("Brak osób w bazie.")
            else:
                tabela = [[o.id, o.imie, o.nazwisko, o.wiek, o.miasto, o.email] for o in osoby]
                print(tabulate(tabela, headers=["ID","Imię","Nazwisko","Wiek","Miasto","Email"], tablefmt="fancy_grid"))

        elif wybor == '3':
            wzorzec = input("Podaj imię lub nazwisko do wyszukania: ")
            wyniki = baza.wyszukaj_osobe(wzorzec)
            for o in wyniki:
                print(o)

        elif wybor == '4':
            id = int(input("ID osoby do edycji: "))
            imie = input("Nowe imię: ")
            nazwisko = input("Nowe nazwisko: ")
            wiek = int(input("Nowy wiek: "))
            miasto = input("Nowe miasto: ")
            email = input("Nowy email: ")
            baza.zmodyfikuj_osobe(id, imie, nazwisko, wiek, miasto, email)
            print("Zaktualizowano dane!")

        elif wybor == '5':
            id = int(input("Podaj ID osoby: "))
            baza.edytuj_kolumne_po_id(id)

        elif wybor == '6':
            id = int(input("ID osoby do usunięcia: "))
            baza.usun_osobe_po_id(id)
            print("Usunięto osobę!")

        elif wybor == '7':
            plik = input("Nazwa pliku TXT (po wpisaniu nazwy stworzy się plik, wpisz bez rozszerzenia lub z .txt): ")
            baza.zapisz_do_txt(plik)
            print(f"Zapisano do {plik}")

        elif wybor == '8':
            plik = input("Nazwa pliku JSON (po wpisaniu nazwy stworzy się plik, wpisz bez rozszerzenia lub z .json): ")
            baza.zapisz_do_json(plik)
            print(f"Zapisano do {plik}")

        elif wybor == '9':
            print("Koniec programu.")
            break

        else:
            print("Nieprawidłowy wybór!")

menu()