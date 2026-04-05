# src/utils/validate_preprocessing.py
"""
Script de validation complète du prétraitement
"""
import cv2
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path
import time

def validate_preprocessing(video_path: str, skip_frames: int = 4):
    """Valide le prétraitement et génère un rapport complet."""
    
    print("🔍 VALIDATION COMPLÈTE DU PRÉTRAITEMENT")
    print("=" * 60)
    
    # Timing
    start = time.time()
    
    # Charger la vidéo
    cap = cv2.VideoCapture(video_path)
    if not cap.isOpened():
        print(f"❌ Impossible d'ouvrir : {video_path}")
        return
    
    # Préprocesseur
    bg_subtractor = cv2.createBackgroundSubtractorMOG2(
        history=200, varThreshold=16.0, detectShadows=False
    )
    kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))
    
    silhouettes = []
    frame_count = 0
    
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        
        if frame_count % skip_frames != 0:
            frame_count += 1
            continue
        
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        fg_mask = bg_subtractor.apply(gray)
        fg_mask = cv2.morphologyEx(fg_mask, cv2.MORPH_OPEN, kernel)
        fg_mask = cv2.morphologyEx(fg_mask, cv2.MORPH_CLOSE, kernel)
        _, binary = cv2.threshold(fg_mask, 127, 255, cv2.THRESH_BINARY)
        silhouettes.append(binary)
        
        frame_count += 1
    
    cap.release()
    
    # Générer GEI
    gei = np.mean([s.astype(np.float32) for s in silhouettes], axis=0)
    gei = cv2.normalize(gei, None, 0, 255, cv2.NORM_MINMAX).astype(np.uint8)
    gei_64 = cv2.resize(gei, (64, 64))
    
    elapsed = time.time() - start
    
    # Rapport
    print(f"\n⏱️  TEMPS : {elapsed:.2f}s {'✅' if elapsed < 2 else '⚠️'}")
    print(f"📊 Silhouettes : {len(silhouettes)} frames")
    
    # Qualité
    sil_ratio = np.mean(silhouettes[len(silhouettes)//2] > 127) * 100
    print(f"📐 Ratio silhouette : {sil_ratio:.1f}% {'✅' if 1 < sil_ratio < 50 else '⚠️'}")
    print(f"🧩 GEI moyenne : {np.mean(gei_64):.1f}/255 {'✅' if 10 < np.mean(gei_64) < 200 else '⚠️'}")
    
    # Sauvegarde
    output_dir = Path("data/processed")
    output_dir.mkdir(exist_ok=True)
    
    cv2.imwrite(str(output_dir / "validation_silhouette.png"), silhouettes[len(silhouettes)//2])
    cv2.imwrite(str(output_dir / "validation_gei.png"), gei_64)
    
    print(f"\n💾 Images sauvegardées dans : data/processed/")
    
    # Affichage Matplotlib
    fig, axes = plt.subplots(1, 2, figsize=(8, 4))
    axes[0].imshow(silhouettes[len(silhouettes)//2], cmap='gray')
    axes[0].set_title(f"Silhouette (frame {len(silhouettes)//2})")
    axes[0].axis('off')
    
    axes[1].imshow(gei_64, cmap='gray')
    axes[1].set_title("GEI Finale (64x64)")
    axes[1].axis('off')
    
    plt.tight_layout()
    plt.show()
    
    print("\n✅ Validation terminée !")


if __name__ == "__main__":
    video = "data/raw/Sujet_01/Sujet_01_Seq_01_normal.mp4"
    validate_preprocessing(video, skip_frames=4)