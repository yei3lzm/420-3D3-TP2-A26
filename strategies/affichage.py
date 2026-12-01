from abc import ABC, abstractmethod

from modeles import Composant


class StrategieAffichage(ABC):

    @abstractmethod
    def formater(self, produit: Composant) -> dict:
        """Retourne les données d'un produit à envoyer au gabarit."""


class AffichageCompact(StrategieAffichage):

    def formater(self, produit: Composant) -> dict:
        return {
            "id": produit.id,
            "nom": produit.nom,
            "prix_total": produit.prix_total(),
            "image_url": produit.image_url,
            "est_bundle": produit.est_bundle(),
        }


class AffichageDetaille(StrategieAffichage):

    def formater(self, produit: Composant) -> dict:
        donnees = {
            "id": produit.id,
            "nom": produit.nom,
            "prix_total": produit.prix_total(),
            "image_url": produit.image_url,
            "description": produit.description,
            "nb_ventes": produit.nb_ventes,
            "est_bundle": produit.est_bundle(),
        }
        if produit.est_bundle():
            donnees["nb_items"] = produit.nb_items()
        return donnees
