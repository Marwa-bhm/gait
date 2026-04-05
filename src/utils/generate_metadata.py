# src/utils/generate_metadata.py
"""
Script utilitaire pour scanner le dataset et générer metadata.csv
"""
import csv
from pathlib import Path

def scan_dataset(data_dir: str = "data/raw") -> list[dict]:
    """
    Scan le dossier data/raw et extrait les infos des fichiers vidéo.
    
    Args:
        data_dir: Chemin vers le dossier contenant les vidéos
        
    Returns:
        Liste de dictionnaires avec les métadonnées
    """
    records = []
    data_path = Path(data_dir)
    
    # Vérifier que le dossier existe
    if not data_path.exists():
        print(f"⚠️ Dossier non trouvé: {data_dir}")
        return records
    
    print(f"🔍 Scan du dossier: {data_dir}")
    
    # Parcourir chaque dossier sujet (Sujet_01, Sujet_02, etc.)
    for subject_folder in sorted(data_path.iterdir()):
        if not subject_folder.is_dir():
            continue
            
        subject_id = subject_folder.name
        print(f"  📁 Sujet trouvé: {subject_id}")
        
        # Parcourir les vidéos de ce sujet
        for video_file in sorted(subject_folder.glob("*.mp4")):
            # Extraire les infos depuis le nom de fichier
            # Ex: Sujet_01_Seq_01_normal.mp4
            parts = video_file.stem.split("_")
            
            sequence_id = parts[2] if len(parts) >= 3 else "unknown"
            condition = parts[3] if len(parts) >= 4 else "normal"
            
            records.append({
                "subject_id": subject_id,
                "sequence_id": sequence_id,
                "condition": condition,
                "angle": "90",  # Valeur par défaut, à ajuster manuellement si besoin
                "duration_sec": "TODO",  # Sera rempli plus tard avec OpenCV
                "file_path": str(video_file).replace("\\", "/")
            })
            print(f"    🎬 Vidéo: {video_file.name}")
    
    return records


def main():
    """Fonction principale"""
    print("🚀 Génération de metadata.csv...\n")
    
    # Scanner le dataset
    metadata = scan_dataset()
    
    if not metadata:
        print("❌ Aucune vidéo trouvée. Vérifie le dossier data/raw/")
        return
    
    # Écrire le fichier CSV
    output_path = "data/metadata.csv"
    with open(output_path, "w", newline="", encoding="utf-8") as f:
        fieldnames = metadata[0].keys()
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(metadata)
    
    print(f"\n✅ Succès !")
    print(f"📊 {len(metadata)} entrées écrites dans: {output_path}")
    print(f"🔍 Aperçu des premières lignes:")
    
    # Afficher un aperçu
    for i, row in enumerate(metadata[:3], 1):
        print(f"   {i}. {row['subject_id']} | {row['sequence_id']} | {row['file_path']}")


if __name__ == "__main__":
    main()