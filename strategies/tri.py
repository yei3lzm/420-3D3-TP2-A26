from abc import ABC, abstractmethod
from modeles import Composant


class StrategieTri(ABC):
    @abstractmethod
    def trier(self, produits: list[Composant]) -> list[Composant]:
        """Retourne une nouvelle liste triée."""
        pass


class AucunTri(StrategieTri):
    """Conserve l'ordre du catalogue (utilisé quand le tri demandé est inconnu)."""

    def trier(self, produits: list[Composant]) -> list[Composant]:
        return list(produits)


class TriParNom(StrategieTri):
    def trier(self, produits: list[Composant]) -> list[Composant]:
        return sorted(produits, key=lambda p: p.nom.lower())


class TriParPrix(StrategieTri):
    def trier(self, produits: list[Composant]) -> list[Composant]:
        return sorted(produits, key=lambda p: p.prix_total())


class TriParPopularite(StrategieTri):
    def trier(self, produits: list[Composant]) -> list[Composant]:
        return sorted(produits, key=lambda p: p.nb_ventes, reverse=True)