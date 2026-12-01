from abc import ABC, abstractmethod
from modeles import Composant

class StrategieAffichage(ABC):
    @abstractmethod
    def formater(self, produits: list[Composant]) -> list[dict]:
        """Retourne la liste des dictionnaires formatés pour le gabarit."""
        pass

class AffichageCompact(StrategieAffichage):
    def formater(self, produits: list[Composant]) -> list[dict]:
        return [
            {
                "id": p.id,
                "nom": p.nom,
                "prix_total": p.prix_total(),
                "image_url": p.image_url,
                "est_bundle": p.est_bundle(),
            }
            for p in produits
        ]

class AffichageDetaille(StrategieAffichage):
    def formater(self, produits: list[Composant]) -> list[dict]:
        resultat = []
        for p in produits:
            donnees = {
                "id": p.id,
                "nom": p.nom,
                "prix_total": p.prix_total(),
                "image_url": p.image_url,
                "description": p.description,
                "nb_ventes": p.nb_ventes,
                "est_bundle": p.est_bundle(),
            }
            if p.est_bundle():
                donnees["nb_items"] = p.nb_items()
            resultat.append(donnees)
        return resultat
