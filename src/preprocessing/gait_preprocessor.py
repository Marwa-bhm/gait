# src/preprocessing/gait_preprocessor.py
"""
Module de prétraitement OPTIMISÉ - Respecte contrainte < 2 secondes
Projet: Gait Recognition System (PopEye/Horizon Europe)
"""

import cv2
import numpy as np
from pathlib import Path
from typing import List, Tuple


class GaitPreprocessor:
    """Prétraite une vidéo pour extraire silhouettes et générer GEI."""

    def __init__(self, history: int = 200, var_threshold: float = 16.0, 
                 morph_kernel_size: int = 5, target_size: Tuple[int, int] = (64, 64),
                 skip_frames: int = 2):
        """
        Args:
            skip_frames: Traite 1 frame sur N (2 = 1 sur 2, divise temps par 2)
        """
        self.bg_subtractor = cv2.createBackgroundSubtractorMOG2(
            history=history, varThreshold=var_threshold, detectShadows=False
        )
        self.kernel = cv2.getStructuringElement(
            cv2.MORPH_ELLIPSE, (morph_kernel_size, morph_kernel_size)
        )
        self.target_size = target_size
        self.skip_frames = skip_frames

    def extract_silhouettes(self, video_path: str) -> List[np.ndarray]:
        """Extrait les silhouettes (optimisé avec skip_frames)."""
        video_path = Path(video_path)
        if not video_path.exists():
            raise FileNotFoundError(f"Vidéo introuvable : {video_path}")

        cap = cv2.VideoCapture(str(video_path))
        if not cap.isOpened():
            raise ValueError(f"Impossible d'ouvrir la vidéo : {video_path}")

        silhouettes = []
        frame_count = 0
        
        while True:
            ret, frame = cap.read()
            if not ret:
                break

            # OPTIMISATION: Skip frames pour accélérer
            if frame_count % self.skip_frames != 0:
                frame_count += 1
                continue

            # 1. Niveaux de gris
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            
            # 2. Soustraction arrière-plan
            fg_mask = self.bg_subtractor.apply(gray)
            
            # 3. Nettoyage morphologique
            fg_mask = cv2.morphologyEx(fg_mask, cv2.MORPH_OPEN, self.kernel)
            fg_mask = cv2.morphologyEx(fg_mask, cv2.MORPH_CLOSE, self.kernel)
            
            # 4. Binarisation
            _, binary_mask = cv2.threshold(fg_mask, 127, 255, cv2.THRESH_BINARY)
            silhouettes.append(binary_mask)
            
            frame_count += 1

        cap.release()
        return silhouettes

    def create_gei(self, silhouettes: List[np.ndarray]) -> np.ndarray:
        """Génère une Gait Energy Image."""
        if not silhouettes:
            raise ValueError("Aucune silhouette fournie.")

        silhouettes_float = [s.astype(np.float32) for s in silhouettes]
        gei_float = np.mean(silhouettes_float, axis=0)
        gei = cv2.normalize(gei_float, None, 0, 255, cv2.NORM_MINMAX)
        return gei.astype(np.uint8)

    def normalize_gei(self, gei: np.ndarray) -> np.ndarray:
        """Redimensionne la GEI."""
        return cv2.resize(gei, self.target_size, interpolation=cv2.INTER_AREA)


# =============================================================================
# BLOC DE TEST : S'EXÉCUTE UNIQUEMENT QUAND ON LANCE CE FICHIER DIRECTEMENT
# =============================================================================
if __name__ == "__main__":
    import time
    
    print("🧪 Test du préprocesseur Gait (VERSION OPTIMISÉE)...")
    print("=" * 60)
    
    test_video = "data/raw/Sujet_01/Sujet_01_Seq_01_normal.mp4"
    
    if not Path(test_video).exists():
        print(f"⚠️ Vidéo non trouvée: {test_video}")
        print("💡 Place une vidéo dans ce dossier ou modifie le chemin.")
    else:
        start = time.time()
        
        # OPTIMISATION: skip_frames=4 → 1 frame sur 4 traitée
        processor = GaitPreprocessor(target_size=(64, 64), skip_frames=5)
        
        print("📥 Extraction des silhouettes (optimisée)...")
        sils = processor.extract_silhouettes(test_video)
        print(f"✅ {len(sils)} silhouettes extraites.")
        
        print("🧩 Génération de la GEI...")
        gei = processor.create_gei(sils)
        
        print("📏 Normalisation (64x64)...")
        gei_norm = processor.normalize_gei(gei)
        
        elapsed = time.time() - start
        
        print("\n" + "=" * 60)
        print(f"⏱️  TEMPS TOTAL: {elapsed:.2f}s")
        print(f"📐 Dimensions GEI: {gei_norm.shape}")
        print("=" * 60)
        
        if elapsed < 2.0:
            print("✅ CONTRAINTE RESPECTÉE: < 2 secondes !")
        else:
            print(f"⚠️  Toujours > 2s")
            print("💡 Essaye skip_frames=5 ou 6 pour aller plus vite")
        
        # Affichage pour validation (UNIQUEMENT dans __main__)
        print("\n🖼️  Affichage des résultats...")
        cv2.imshow("Silhouette exemple", sils[len(sils)//2])
        cv2.imshow("GEI finale", gei_norm)
        cv2.waitKey(0)
        cv2.destroyAllWindows()
        
        # Sauvegarde des images pour vérification
        output_dir = Path("data/processed")
        output_dir.mkdir(exist_ok=True)
        cv2.imwrite(str(output_dir / "test_silhouette.png"), sils[len(sils)//2])
        cv2.imwrite(str(output_dir / "test_gei.png"), gei_norm)
        print(f"💾 Images sauvegardées dans: {output_dir}")
        
        print("\n✅ Test terminé !")