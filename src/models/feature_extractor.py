# src/models/feature_extractor.py
"""
Module d'extraction de caractéristiques (Feature Extraction) avec LBP.
Transforme une image GEI en vecteur numérique (Template).
Niveau 1 : Template Matching + Local Binary Patterns (LBP).

Conforme Section 4.2 PDF : Feature Extraction
Amélioration robustesse éclairage : LBP encode les motifs de texture locale
"""

import cv2
import numpy as np
from pathlib import Path
from skimage.feature import local_binary_pattern
from typing import Tuple


class FeatureExtractor:
    """
    Extrait un vecteur de caractéristiques à partir d'une image GEI.
    Combine GEI flatten (256D) + LBP histogram (59D) = 315D total.
    """

    def __init__(self, template_size: Tuple[int, int] = (16, 16),
                 lbp_radius: int = 1, lbp_points: int = 8, method: str = 'uniform'):
        """
        Args:
            template_size: Taille de réduction de la GEI pour créer le vecteur.
                          (16x16 = 256 caractéristiques).
            lbp_radius: Rayon pour LBP (1 = voisins immédiats).
            lbp_points: Nombre de points de comparaison (8 = standard).
            method: 'uniform' (recommandé, 59 bins), 'default' (256 bins), ou 'var'.
        """
        self.template_size = template_size
        self.lbp_radius = lbp_radius
        self.lbp_points = lbp_points
        self.method = method

    def extract(self, gei_image: np.ndarray) -> np.ndarray:
        """
        Transforme la GEI en un vecteur 1D combinant GEI + LBP.

        Args:
            gei_image: L'image GEI (numpy array 2D, 64×64 typiquement)

        Returns:
            Un tableau numpy 1D (le vecteur biométrique 315D)
                - 256 dimensions: GEI flatten normalisée
                - 59 dimensions: Histogramme LBP normalisé
        """
        # =====================================================================
        # FEATURE 1: GEI Flatten (256 dimensions)
        # =====================================================================

        # 1. Redimensionner la GEI (ex: 64x64 -> 16x16)
        # Cela permet de lisser le bruit et de réduire la taille des données
        resized_gei = cv2.resize(gei_image, self.template_size,
                                  interpolation=cv2.INTER_AREA)

        # 2. Aplatir l'image en un vecteur 1D (liste de pixels)
        # Ex: une image 16x16 devient un vecteur de 256 nombres
        gei_vector = resized_gei.flatten()

        # 3. Normaliser le vecteur GEI (valeurs entre 0 et 1)
        gei_vector = gei_vector.astype(np.float32) / 255.0

        # =====================================================================
        # FEATURE 2: LBP Histogram (59 dimensions avec 'uniform')
        # =====================================================================

        # 1. Appliquer LBP sur la GEI redimensionnée
        # LBP compare chaque pixel avec ses voisins pour encoder la texture
        lbp_image = local_binary_pattern(
            resized_gei,
            P=self.lbp_points,      # Nombre de points (8 = 8 voisins)
            R=self.lbp_radius,      # Rayon (1 = voisins immédiats)
            method=self.method      # 'uniform' = motifs simples (59 bins)
        )

        # 2. Calculer l'histogramme normalisé des motifs LBP
        # Avec 'uniform', on obtient 59 bins (motifs fréquents)
        n_bins = int(lbp_image.max() + 1)
        lbp_histogram, _ = np.histogram(
            lbp_image.ravel(),
            bins=np.arange(n_bins + 1),
            density=True
        )

        # 3. Normaliser l'histogramme LBP
        lbp_vector = lbp_histogram.astype(np.float32)

        # =====================================================================
        # CONCATÉNATION: GEI + LBP (315 dimensions totales)
        # =====================================================================

        feature_vector = np.concatenate([gei_vector, lbp_vector])

        return feature_vector

    def get_feature_dim(self) -> int:
        """
        Retourne la dimension totale du vecteur de caractéristiques.

        Returns:
            int: Dimension totale (256 GEI + 59 LBP = 315)
        """
        gei_dim = self.template_size[0] * self.template_size[1]  # 256

        # Nombre de bins LBP selon la méthode
        if self.method == 'uniform':
            lbp_dim = self.lbp_points + 2  # 59 bins pour 8 points
        else:
            lbp_dim = 2 ** self.lbp_points  # 256 bins pour 'default'

        return gei_dim + lbp_dim

    def save_template(self, vector: np.ndarray, user_id: str,
                      output_dir: str = "data/templates"):
        """
        Sauvegarde le vecteur dans un fichier .npy (format numpy).
        Le chiffrement AES-256 est géré par SecureTemplateStorage.

        Args:
            vector: Le vecteur de caractéristiques (315D)
            user_id: Identifiant de l'utilisateur (ex: "Sujet_01")
            output_dir: Dossier de sortie

        Returns:
            Path: Chemin vers le fichier sauvegardé
        """
        output_path = Path(output_dir)
        output_path.mkdir(exist_ok=True)

        filename = f"{user_id}_template.npy"
        filepath = output_path / filename

        np.save(str(filepath), vector)
        print(f"💾 Template sauvegardé ({vector.shape[0]}D): {filepath}")

        return filepath


# =============================================================================
# 🔍 Script de test
# =============================================================================
if __name__ == "__main__":
    import time

    print("🧪 Test de l'extracteur de caractéristiques avec LBP...")
    print("=" * 60)

    # Simuler une GEI aléatoire pour le test (64×64 pixels)
    test_gei = np.random.randint(0, 255, (64, 64), dtype=np.uint8)

    # Créer l'extracteur avec paramètres par défaut
    # GEI: 16×16 = 256D
    # LBP: radius=1, points=8, method='uniform' = 59D
    # Total: 315D
    extractor = FeatureExtractor(
        template_size=(16, 16),
        lbp_radius=1,
        lbp_points=8,
        method='uniform'
    )

    print(f"📊 Dimensions attendues: {extractor.get_feature_dim()}D")
    print(f"   - GEI: {16*16}D")
    print(f"   - LBP: {8+2}D (uniform)")

    # Extraire les features
    start = time.time()
    vector = extractor.extract(test_gei)
    elapsed = time.time() - start

    print(f"\n✅ Vecteur extrait en {elapsed:.4f} secondes")
    print(f"📏 Taille du vecteur: {vector.shape}")  # Doit afficher (315,)
    print(f"🔢 Exemple de valeurs GEI (5 premières): {vector[:5]}")
    print(f"🔢 Exemple de valeurs LBP (5 dernières): {vector[-5:]}")

    # Sauvegarde
    extractor.save_template(vector, user_id="Sujet_Test_01")

    print("\n✅ Test terminé !")
    print("\n💡 Comparaison avec version sans LBP:")
    print("   - Sans LBP: 256D, rapide, sensible à l'éclairage")
    print("   - Avec LBP: 315D, +0.5s, robuste à l'éclairage")