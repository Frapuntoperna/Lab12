from dataclasses import dataclass

@dataclass
class Magazzino:
    id : int
    nome : str
    citta : str
    superficie : float
    capienza : float
    attivo : int

    def __str__(self):
        return f'{self.id} - {self.nome} - {self.citta} - {self.superficie} - {self.capienza} - {self.attivo}'

    def __hash__(self):
        return hash(self.id)