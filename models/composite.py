from abc import ABC

from modeles.composant import Composant


class Composite(Composant, ABC):
    """Élément qui regroupe d'autres composants (feuilles ou composites)."""

    def __init__(self, id: int, nom: str, description: str, prix: float,
                 nb_ventes: int, image_url: str):
        super().__init__(id, nom, description, prix, nb_ventes, image_url)
        self.enfants: list[Composant] = []

    def ajouter(self, enfant: Composant) -> None:
        self.enfants.append(enfant)

    def prix_brut(self) -> float:
        return sum(enfant.prix_brut() for enfant in self.enfants)

    def nb_items(self) -> int:
        return sum(enfant.nb_items() for enfant in self.enfants)

    def est_bundle(self) -> bool:
        return True
