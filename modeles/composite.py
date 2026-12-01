from abc import ABC, abstractmethod
from .composant import Composant

class Composite(Composant, ABC):
    def __init__(self, id: int, nom: str, description: str, prix: float, nb_ventes: int, image_url: str):
        super().__init__(id, nom, description, prix, nb_ventes, image_url)
        self.enfants: list[Composant] = []

    def ajouter(self, composant: Composant) -> None:
        self.enfants.append(composant)

    def retirer(self, composant: Composant) -> None:
        self.enfants.remove(composant)

    def est_bundle(self) -> bool:
        return True

    def nb_items(self) -> int:
        return len(self.enfants)

    @abstractmethod
    def prix_total(self) -> float:
        pass