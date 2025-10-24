from dataclasses import dataclass

@dataclass
class Osoba:
    id: int
    imie: str
    nazwisko: str
    wiek: int
    miasto: str
    email: str