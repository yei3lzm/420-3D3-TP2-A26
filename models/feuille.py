from abc import ABC

from modeles.composant import Composant


class Feuille(Composant, ABC):
    """Élément sans enfants."""

    def prix_brut(self) -> float:
        return self.prix

    def nb_items(self) -> int:
        return 1

    def est_bundle(self) -> bool:
        return False
