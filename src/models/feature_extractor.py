# src/models/feature_extractor.py
"""
Module d'extraction de caractéristiques (Feature Extraction).
Transforme une image GEI en vecteur numérique (Template).
Niveau 1 : Template Matching (Simplifié).
"""

import cv2
import numpy as np
from pathlib import Path


class FeatureExtractor:
    """
    Extrait un vecteur de caractéristiques à partir d'une image GEI.
    """

    def __init__(self, template_size: tuple = (16, 16)):
        """
        Args:
            template_size: Taille de réduction de la GEI pour créer le vecteur.
                           (16x16 = 256 caractéristiques).
                           Plus petit = plus rapide mais moins précis.
                           Plus grand = plus précis mais plus lent.
        """
        self.template_size = template_size

    def extract(self, gei_image: np.ndarray) -> np.ndarray:
        """
        Transforme la GEI en un vecteur 1D (template).
        
        Args:
            gei_image: L'image GEI (numpy array 2D)
            
        Returns:
            Un tableau numpy 1D (le vecteur biométrique)
        """
        # 1. Redimensionner la GEI (ex: 64x64 -> 16x16)
        # Cela permet de lisser le bruit et de réduire la taille des données
        resized_gei = cv2.resize(gei_image, self.template_size, interpolation=cv2.INTER_AREA)
        
        # 2. Aplatir l'image en un vecteur 1D (liste de pixels)
        # Ex: une image 16x16 devient un vecteur de 256 nombres
        feature_vector = resized_gei.flatten()
        
        # 3. Normaliser le vecteur (optionnel mais recommandé)
        # Met les valeurs entre 0 et 1 pour faciliter les calculs
        feature_vector = feature_vector.astype(np.float32) / 255.0
        
        return feature_vector

    def save_template(self, vector: np.ndarray, user_id: str, output_dir: str = "data/templates"):
        """
        Sauvegarde le vecteur dans un fichier .npy (format numpy).
        Dans la Phase 2.2, on ajoutera le chiffrement AES-256 ici.
        """
        output_path = Path(output_dir)
        output_path.mkdir(exist_ok=True)
        
        filename = f"{user_id}_template.npy"
        filepath = output_path / filename
        
        np.save(str(filepath), vector)
        print(f"💾 Template sauvegardé : {filepath}")
        return filepath


# 🔍 Script de test
if __name__ == "__main__":
    import time
    
    print("🧪 Test de l'extracteur de caractéristiques...")
    print("=" * 60)
    
    # On réutilise la GEI qu'on a générée tout à l'heure pour le test
    # (Ici on va simuler une GEI aléatoire pour que le script marche tout seul)
    # Si tu as gardé l'image 'gei_norm' en mémoire, c'est mieux, mais pour ce script :
    test_gei = np.random.randint(0, 255, (64, 64), dtype=np.uint8)
    
    extractor = FeatureExtractor(template_size=(16, 16)) # 16x16 = 256 features
    
    start = time.time()
    vector = extractor.extract(test_gei)
    elapsed = time.time() - start
    
    print(f"✅ Vecteur extrait en {elapsed:.4f} secondes")
    print(f"📏 Taille du vecteur : {vector.shape}") # Doit afficher (256,)
    print(f"🔢 Exemple de valeurs : {vector[:5]}") # Affiche les 5 premiers chiffres
    
    # Sauvegarde
    extractor.save_template(vector, user_id="Sujet_Test_01")
    
    print("\n✅ Test terminé !")
    #print("💡 Prochaine étape : Comparer deux vecteurs pour voir s'ils correspondent.")
