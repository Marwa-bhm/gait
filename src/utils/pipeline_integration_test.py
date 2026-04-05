# src/utils/pipeline_integration_test.py

"""
Pipeline d'intégration complet : Vidéo → GEI → Vecteur → Matching
Test fonctionnel sur données réelles (Phase 2.1.4)
"""

import sys
from pathlib import Path
import time
import numpy as np

# Ajoute le dossier racine au path pour importer nos modules
sys.path.append(str(Path(__file__).parent.parent.parent))

from src.preprocessing.gait_preprocessor import GaitPreprocessor
from src.models.feature_extractor import FeatureExtractor
from src.models.matching import GaitMatcher

from src.security.secure_storage import SecureTemplateStorage


def run_pipeline(video_path: str, database: dict, threshold: float = 0.75):
    """
    Exécute le pipeline complet d'identification sur une vidéo.
    
    Args:
        video_path: Chemin vers la vidéo à identifier
        database: Dict {user_id: feature_vector}
        threshold: Seuil de décision
        
    Returns:
        (matched_id, score, elapsed_time)
    """
    print(f"\n Chargement vidéo: {Path(video_path).name}")
    print("="*60)
    
    start = time.time()
    
    # 1️⃣ PRÉTRAITEMENT
    print("⏳ [1/3] Prétraitement vidéo (Extraction silhouettes + GEI)...")
    preprocessor = GaitPreprocessor(target_size=(64, 64), skip_frames=4)
    silhouettes = preprocessor.extract_silhouettes(video_path)
    gei = preprocessor.create_gei(silhouettes)
    gei_norm = preprocessor.normalize_gei(gei)
    print(f"   ✅ GEI générée en {time.time()-start:.2f}s | Forme: {gei_norm.shape}")
    
    # 2️⃣ EXTRACTION DES CARACTÉRISTIQUES
    print("⏳ [2/3] Extraction du vecteur biométrique...")
    extractor = FeatureExtractor(template_size=(16, 16))
    query_vector = extractor.extract(gei_norm)
    print(f"   ✅ Vecteur extrait | Taille: {query_vector.shape}")
    
    # 3️⃣ MATCHING
    print("⏳ [3/3] Comparaison avec la base de données...")
    matcher = GaitMatcher(threshold=threshold)
    matched_id, score = matcher.match(query_vector, database)
    
    elapsed = time.time() - start
    
    # RÉSULTATS
    print("\n" + "="*60)
    print("📊 RÉSULTAT FINAL")
    print("="*60)
    print(f"🆔 Identité trouvée : {matched_id if matched_id else 'INCONNU'}")
    print(f"🎯 Score de similarité : {score:.4f}")
    print(f"📏 Seuil appliqué : {threshold}")
    print(f"⏱️ Temps total pipeline : {elapsed:.2f}s")
    
    if elapsed < 2.0:
        print("✅ CONTRAINTE TEMPS RESPECTÉE (< 2s)")
    else:
        print("⚠️ Dépassement temps (> 2s) - À optimiser si requis")
        
    print("="*60)
    return matched_id, score, elapsed


if __name__ == "__main__":
    
    
    print("🧪 TEST DU PIPELINE COMPLET (DONNÉES RÉELLES)")
    print("ℹ️  Ce script simule une base avec 1 vidéo par sujet pour la démo.")
    print("💡 Pour un vrai test, remplace 'database_demo' par tes vrais templates.")
    
    # 🔹 BASE DE DONNÉES DÉMO (1 template par sujet)
    # Dans la Phase 2.2, ces vecteurs seront chiffrés et stockés en DB
    database_demo = {
        "Sujet_01": np.load("data/templates/Sujet_Test_01_template.npy") if Path("data/templates/Sujet_Test_01_template.npy").exists() else np.random.rand(256),
        "Sujet_02": np.random.rand(256).astype(np.float32),
        "Sujet_03": np.random.rand(256).astype(np.float32),
    }
    
    # 🔹 VIDÉO DE TEST (Modifie ce chemin avec une de TES vidéos)
    test_video = "data/raw/Sujet_01/Sujet_01_Seq_02_fast.mp4"
    
    if not Path(test_video).exists():
        print(f"\n❌ Vidéo non trouvée : {test_video}")
        print("💡 Modifie la variable 'test_video' avec un chemin valide.")
    else:
        run_pipeline(test_video, database_demo, threshold=0.75)
        
    print("\n✅ Test pipeline terminé !")
    
    print("🔐 Initialisation du stockage sécurisé...")
storage = SecureTemplateStorage()

# Pour l'enrôlement (simulation)
# storage.save_template("Sujet_01", vector_exemple)

# Pour l'identification
database_vectors = {}
for user_id in storage.list_templates():
    database_vectors[user_id] = storage.load_template(user_id)

print(f"✅ {len(database_vectors)} templates chargés et déchiffrés en mémoire.")