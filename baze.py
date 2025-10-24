import sqlite3
import json
from people import Osoba 

class BazaDanych:
    def __init__(self, nazwa_pliku: str = "baza_osob.db"):
        self.nazwa_pliku = nazwa_pliku
        self._utworz_tabele()

    def _polaczenie(self):
        conn = sqlite3.connect(self.nazwa_pliku)
        conn.row_factory = sqlite3.Row
        return conn

    def _utworz_tabele(self):
        with self._polaczenie() as conn:
            cursor = conn.cursor()
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS osoby (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    imie TEXT NOT NULL,
                    nazwisko TEXT NOT NULL,
                    wiek INTEGER NOT NULL,
                    miasto TEXT NOT NULL,
                    email TEXT NOT NULL
                )
            ''')
            conn.commit()

    def dodaj_osobe(self, imie, nazwisko, wiek, miasto, email):
        with self._polaczenie() as conn:
            cursor = conn.cursor()
            cursor.execute(
                'INSERT INTO osoby (imie, nazwisko, wiek, miasto, email) VALUES (?, ?, ?, ?, ?)',
                (imie, nazwisko, wiek, miasto, email)
            )
            conn.commit()

    def pobierz_osoby(self):
        with self._polaczenie() as conn:
            cursor = conn.cursor()
            cursor.execute('SELECT * FROM osoby')
            rekordy = cursor.fetchall()
            return [Osoba(**r) for r in map(dict, rekordy)]

    def wyszukaj_osobe(self, pattern):
        with self._polaczenie() as conn:
            cursor = conn.cursor()
            cursor.execute('SELECT * FROM osoby WHERE imie LIKE ? OR nazwisko LIKE ?', (f'%{pattern}%', f'%{pattern}%'))
            rekordy = cursor.fetchall()
            return [Osoba(**r) for r in map(dict, rekordy)]

    def zmodyfikuj_osobe(self, id, imie, nazwisko, wiek, miasto, email):
        with self._polaczenie() as conn:
            cursor = conn.cursor()
            cursor.execute('''
                UPDATE osoby SET imie=?, nazwisko=?, wiek=?, miasto=?, email=? WHERE id=?
            ''', (imie, nazwisko, wiek, miasto, email, id))
            conn.commit()

    def usun_osobe_po_id(self, id):
        with self._polaczenie() as conn:
            cursor = conn.cursor()
            cursor.execute('DELETE FROM osoby WHERE id=?', (id,))
            conn.commit()

    def zapisz_do_txt(self, nazwa_pliku):
        if not nazwa_pliku.endswith('.txt'):
            nazwa_pliku += '.txt'
        osoby = self.pobierz_osoby()
        with open(nazwa_pliku, 'w', encoding='utf-8') as f:
            for o in osoby:
                f.write(f'ID: {o.id}, Imie: {o.imie}, Nazwisko: {o.nazwisko}, Wiek: {o.wiek}, Miasto: {o.miasto}, Email: {o.email}\n')

    def zapisz_do_json(self, nazwa_pliku):
        if not nazwa_pliku.endswith('.json'):
            nazwa_pliku += '.json'
        osoby = self.pobierz_osoby()
        with open(nazwa_pliku, 'w', encoding='utf-8') as f:
            json.dump([o.__dict__ for o in osoby], f, ensure_ascii=False, indent=4)
    def edytuj_kolumne_po_id(self, id):
        osoba = None
        for o in self.pobierz_osoby():
            if o.id == id:
                osoba = o
                break
        if not osoba:
            print("Nie ma osoby o takim ID")
            return

        kolumny = ["imie", "nazwisko", "wiek", "miasto", "email"]
        for idx, kol in enumerate(kolumny, 1):
            print(f"{idx}. {kol} (aktualnie: {getattr(osoba, kol)})")

        wybor = int(input("Wybierz kolumnę do edycji (numer): "))
        if 1 <= wybor <= len(kolumny):
            nowa_wartosc = input("Podaj nową wartość: ")
            if kolumny[wybor-1] == "wiek":
                nowa_wartosc = int(nowa_wartosc)
            with self._polaczenie() as conn:
                cursor = conn.cursor()
                cursor.execute(f"UPDATE osoby SET {kolumny[wybor-1]} = ? WHERE id = ?", (nowa_wartosc, id))
                conn.commit()
            print("Zaktualizowano kolumnę!")
        else:
            print("Nieprawidłowy wybór")
