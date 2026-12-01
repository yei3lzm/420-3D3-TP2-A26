from abc import ABC
from .composant import Composant

class Feuille(Composant, ABC):
    def est_bundle(self) -> bool:
        return False

    def prix_total(self) -> float:
        return self.prix