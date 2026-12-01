from abc import ABC, abstractmethod


class Composant(ABC):
    """Contrat commun à tous les éléments du catalogue (feuilles et composites)."""

    def __init__(self, id: int, nom: str, description: str, prix: float,
                 nb_ventes: int, image_url: str):
        self.id = id
        self.nom = nom
        self.description = description
        self.prix = prix
        self.nb_ventes = nb_ventes
        self.image_url = image_url

    @abstractmethod
    def prix_brut(self) -> float:
        """Prix non arrondi, utilisé pour les calculs récursifs."""

    def prix_total(self) -> float:
        # On arrondit seulement le résultat final pour ne pas cumuler
        # les erreurs d'arrondi à chaque niveau d'imbrication.
        return round(self.prix_brut(), 2)

    @abstractmethod
    def nb_items(self) -> int:
        """Nombre de produits individuels contenus."""

    @abstractmethod
    def est_bundle(self) -> bool:
        """Indique si l'élément regroupe d'autres éléments."""
