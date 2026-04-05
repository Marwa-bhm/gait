# src/security/secure_storage.py
"""
Module de stockage sécurisé pour les templates biométriques.
Intègre le chiffrement AES-256-GCM avant sauvegarde.
Conforme RGPD Art. 32 et Section 4.3 du cahier des charges.
"""

import json
import numpy as np
from pathlib import Path
from crypto_manager import AESCryptoManager


class SecureTemplateStorage:
    """
    Gère le stockage et la récupération sécurisés des templates biométriques.
    """

    def __init__(self, storage_dir: str = "data/templates", key_file: str = "data/keys/master.key"):
        """
        Args:
            storage_dir: Dossier où stocker les fichiers chiffrés
            key_file: Chemin vers la clé maître (créée automatiquement si absente)
        """
        self.storage_dir = Path(storage_dir)
        self.storage_dir.mkdir(parents=True, exist_ok=True)
        
        # Gestion de la clé
        self.key_path = Path(key_file)
        self.key_path.parent.mkdir(parents=True, exist_ok=True)
        
        if self.key_path.exists():
            self.crypto = AESCryptoManager(key=AESCryptoManager.load_key_from_file(str(self.key_path)))
            print(f"🔑 Clé de chiffrement chargée depuis : {key_file}")
        else:
            self.crypto = AESCryptoManager()
            self.crypto.save_key_to_file(str(self.key_path))
            print(f"🆕 Nouvelle clé générée et sauvegardée : {key_file}")
            print("⚠️  IMPORTANT : Ne jamais committer ce fichier dans Git !")

    def save_template(self, user_id: str, vector: np.ndarray):
        """
        Chiffre et sauvegarde un vecteur biométrique.
        
        Args:
            user_id: Identifiant pseudonymisé (ex: Sujet_01)
            vector: Vecteur numpy (ex: 256D)
        """
        # 1. Sérialiser le vecteur en bytes
        vector_bytes = vector.tobytes()
        
        # 2. Chiffrer
        encrypted_data = self.crypto.encrypt(vector_bytes)
        
        # 3. Sauvegarder dans un fichier JSON (contient ciphertext, iv, tag)
        file_path = self.storage_dir / f"{user_id}_encrypted.json"
        
        payload = {
            "user_id": user_id,
            "vector_shape": vector.shape,
            "dtype": str(vector.dtype),
            **encrypted_data  # ciphertext, iv, tag
        }
        
        with open(file_path, 'w', encoding='utf-8') as f:
            json.dump(payload, f, indent=2)
        
        print(f"💾 Template chiffré sauvegardé : {file_path}")
        return file_path

    def load_template(self, user_id: str) -> np.ndarray:
        """
        Charge et déchiffre un vecteur biométrique.
        
        Args:
            user_id: Identifiant pseudonymisé
            
        Returns:
            Vecteur numpy déchiffré
        """
        file_path = self.storage_dir / f"{user_id}_encrypted.json"
        
        if not file_path.exists():
            raise FileNotFoundError(f"Template introuvable : {file_path}")
        
        with open(file_path, 'r', encoding='utf-8') as f:
            payload = json.load(f)
        
        # 1. Déchiffrer
        decrypted_bytes = self.crypto.decrypt(
            payload['ciphertext'], 
            payload['iv'], 
            payload['tag']
        )
        
        # 2. Reconstruire le vecteur numpy
        shape = tuple(payload['vector_shape'])
        dtype = np.dtype(payload['dtype'])
        vector = np.frombuffer(decrypted_bytes, dtype=dtype).reshape(shape)
        
        return vector

    def list_templates(self) -> list:
        """Liste tous les utilisateurs enregistrés."""
        return [f.stem.replace('_encrypted', '') for f in self.storage_dir.glob("*.json")]


# 🔍 Script de test
if __name__ == "__main__":
    print("🔐 Test du stockage sécurisé...")
    print("=" * 60)
    
    # 1. Initialiser le stockage
    storage = SecureTemplateStorage()
    
    # 2. Créer un faux template
    import numpy as np
    test_vector = np.random.rand(256).astype(np.float32)
    
    # 3. Sauvegarder chiffré
    print("\n1️⃣  Sauvegarde chiffrée...")
    storage.save_template("Sujet_Test_01", test_vector)
    
    # 4. Charger et déchiffrer
    print("\n2️⃣  Chargement et déchiffrement...")
    loaded_vector = storage.load_template("Sujet_Test_01")
    
    # 5. Vérifier l'intégrité
    print("\n3️⃣  Vérification d'intégrité...")
    if np.allclose(test_vector, loaded_vector):
        print("   ✅ VECTEUR RESTAURÉ À L'IDENTIQUE !")
    else:
        print("   ❌ ERREUR : Vecteur corrompu")
    
    print("\n✅ Test de stockage sécurisé terminé !")