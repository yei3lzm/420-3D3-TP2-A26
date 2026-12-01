from modeles.composite import Composite


class Bundle(Composite):
    """Un regroupement de produits numériques ou d'autres bundles, vendu avec un rabais."""

    def __init__(self, id: int, nom: str, description: str, prix: float,
                 nb_ventes: int, image_url: str, rabais: float = 0.0):
        super().__init__(id, nom, description, prix, nb_ventes, image_url)
        self.rabais = rabais

    def prix_brut(self) -> float:
        return super().prix_brut() * (1 - self.rabais)
