# src/utils/test_video_opencv.py
"""
Script de test pour vérifier qu'OpenCV peut lire les vidéos du dataset
"""
import cv2
from pathlib import Path

def test_video(video_path: str) -> bool:
    """
    Teste si une vidéo est lisible par OpenCV.
    
    Args:
        video_path: Chemin vers le fichier vidéo
        
    Returns:
        True si lisible, False sinon
    """
    print(f"\n🔍 Test: {video_path}")
    
    # Ouvrir la vidéo
    cap = cv2.VideoCapture(video_path)
    
    if not cap.isOpened():
        print("   ❌ ÉCHEC: Impossible d'ouvrir la vidéo")
        print("   💡 Vérifie: le chemin, le codec, ou installe ffmpeg")
        return False
    
    # Récupérer les informations
    fps = cap.get(cv2.CAP_PROP_FPS)
    frame_count = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
    width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
    height = int(cv2.CAP_PROP_FRAME_HEIGHT)
    duration = frame_count / fps if fps > 0 else 0
    
    print(f"   ✅ Vidéo lisible !")
    print(f"   📐 Résolution: {width}x{height}")
    print(f"   🎞️ Images: {frame_count} frames à {fps:.1f} FPS")
    print(f"   ⏱️ Durée: {duration:.1f} secondes")
    
    # Libérer les ressources
    cap.release()
    return True


def test_all_videos(data_dir: str = "data/raw"):
    """Teste toutes les vidéos du dossier"""
    print("🎬 Test de lisibilité OpenCV - Dataset Gait Recognition\n")
    
    data_path = Path(data_dir)
    success_count = 0
    total_count = 0
    
    for video_file in sorted(data_path.rglob("*.mp4")):
        total_count += 1
        if test_video(str(video_file)):
            success_count += 1
    
    # Résumé
    print(f"\n{'='*60}")
    print(f"📊 RÉSUMÉ: {success_count}/{total_count} vidéos lisibles")
    
    if success_count == total_count and total_count > 0:
        print("🎉 Parfait ! Toutes les vidéos sont compatibles OpenCV.")
    elif total_count == 0:
        print("⚠️ Aucune vidéo .mp4 trouvée dans data/raw/")
    else:
        print("⚠️ Certaines vidéos posent problème. Vérifie les codecs.")
    print(f"{'='*60}")


if __name__ == "__main__":
    test_all_videos()