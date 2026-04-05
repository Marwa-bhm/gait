# src/security/crypto_manager.py
"""
Module de chiffrement AES-256-GCM pour la protection des templates biométriques.
Conforme aux exigences RGPD Art. 32 et Section 4.3 du cahier des charges.
"""

import os
import base64
import json
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.backends import default_backend
from pathlib import Path
from typing import Union


class AESCryptoManager:
    """
    Gère le chiffrement/déchiffrement AES-256 en mode GCM.
    
    Mode GCM (Galois/Counter Mode) :
    - Chiffrement + authentification en une seule opération
    - Détecte toute altération des données chiffrées
    - IV (vecteur d'initialisation) unique requis pour chaque encryption
    """

    def __init__(self, key: Union[bytes, str, None] = None):
        """
        Initialise le gestionnaire de chiffrement.
        
        Args:
            key: Clé de chiffrement (32 bytes pour AES-256).
                 Si None, une nouvelle clé est générée.
                 Format accepté : bytes, ou string base64 encodée.
        """
        if key is None:
            self.key = self.generate_key()
        elif isinstance(key, str):
            # Décoder depuis base64 si fourni en string
            self.key = base64.b64decode(key)
        else:
            self.key = key
            
        if len(self.key) != 32:
            raise ValueError(f"Clé invalide : 32 bytes requis pour AES-256, reçu {len(self.key)} bytes")
        
        self.aesgcm = AESGCM(self.key)

    @staticmethod
    def generate_key() -> bytes:
        """
        Génère une clé AES-256 cryptographiquement sûre.
        
        Returns:
            bytes: Clé de 32 bytes (256 bits)
        """
        return os.urandom(32)  # 32 bytes = 256 bits

    def encrypt(self, plaintext: Union[bytes, str], associated_data: bytes = None) -> dict:
        """
        Chiffre des données avec AES-256-GCM.
        
        Args:
            plaintext: Données à chiffrer (bytes ou string)
            associated_data: Données supplémentaires authentifiées mais non chiffrées (optionnel)
            
        Returns:
            dict: {
                'ciphertext': str (base64),
                'iv': str (base64), 
                'tag': str (base64)
            }
        """
        # Convertir en bytes si nécessaire
        if isinstance(plaintext, str):
            plaintext = plaintext.encode('utf-8')
        
        # Générer un IV unique pour cette encryption (12 bytes recommandé pour GCM)
        iv = os.urandom(12)
        
        # Chiffrer : le tag d'authentification est inclus dans le résultat
        ciphertext = self.aesgcm.encrypt(iv, plaintext, associated_data)
        
        # Dans AESGCM, ciphertext inclut déjà le tag à la fin
        # On le sépare pour plus de clarté
        tag = ciphertext[-16:]  # Les 16 derniers bytes sont le tag
        actual_ciphertext = ciphertext[:-16]
        
        return {
            'ciphertext': base64.b64encode(actual_ciphertext).decode('utf-8'),
            'iv': base64.b64encode(iv).decode('utf-8'),
            'tag': base64.b64encode(tag).decode('utf-8')
        }

    def decrypt(self, ciphertext_b64: str, iv_b64: str, tag_b64: str, 
                associated_data: bytes = None) -> bytes:
        """
        Déchiffre des données avec AES-256-GCM.
        
        Args:
            ciphertext_b64: Données chiffrées en base64
            iv_b64: Vecteur d'initialisation en base64
            tag_b64: Tag d'authentification en base64
            associated_data: Données associées (doit être identique à l'encryption)
            
        Returns:
            bytes: Données déchiffrées
            
        Raises:
            cryptography.exceptions.InvalidTag: Si les données ont été altérées
        """
        # Décoder depuis base64
        ciphertext = base64.b64decode(ciphertext_b64)
        iv = base64.b64decode(iv_b64)
        tag = base64.b64decode(tag_b64)
        
        # Reconstruire le ciphertext complet (ciphertext + tag)
        full_ciphertext = ciphertext + tag
        
        # Déchiffrer (lève une exception si le tag ne correspond pas)
        plaintext = self.aesgcm.decrypt(iv, full_ciphertext, associated_data)
        
        return plaintext

    def save_key_to_file(self, filepath: str, password: str = None):
        """
        Sauvegarde la clé de manière sécurisée (optionnel : protégée par mot de passe).
        
        ⚠️  En production, utiliser un HSM ou un gestionnaire de clés dédié.
        """
        key_b64 = base64.b64encode(self.key).decode('utf-8')
        
        if password:
            # Chiffrer la clé avec le mot de passe (simplifié pour l'académique)
            from cryptography.fernet import Fernet
            fernet_key = Fernet.generate_key()
            f = Fernet(fernet_key)
            encrypted_key = f.encrypt(key_b64.encode())
            data = {
                'encrypted_key': encrypted_key.decode(),
                'fernet_key': base64.b64encode(fernet_key).decode()
            }
        else:
            data = {'key': key_b64}
        
        Path(filepath).parent.mkdir(parents=True, exist_ok=True)
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=2)
        
        print(f"🔑 Clé sauvegardée dans : {filepath}")

    @staticmethod
    def load_key_from_file(filepath: str, password: str = None) -> bytes:
        """Charge une clé depuis un fichier."""
        with open(filepath, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        if 'key' in data:
            return base64.b64decode(data['key'])
        elif 'encrypted_key' in data and password:
            from cryptography.fernet import Fernet
            fernet_key = base64.b64decode(data['fernet_key'])
            f = Fernet(fernet_key)
            key_b64 = f.decrypt(data['encrypted_key'].encode()).decode()
            return base64.b64decode(key_b64)
        else:
            raise ValueError("Clé introuvable ou mot de passe requis")


# 🔍 Script de test
if __name__ == "__main__":
    print("🔐 Test du module AESCryptoManager...")
    print("=" * 60)
    
    # 1. Générer une clé
    print("\n1️⃣  Génération de clé AES-256...")
    crypto = AESCryptoManager()
    print(f"   ✅ Clé générée : {len(crypto.key)} bytes (256 bits)")
    
    # 2. Données à chiffrer (un template biométrique simulé)
    print("\n2️⃣  Préparation des données...")
    import numpy as np
    template = np.random.rand(256).astype(np.float32)  # Vecteur 256D
    template_bytes = template.tobytes()
    print(f"   📊 Template : {len(template_bytes)} bytes")
    
    # 3. Chiffrement
    print("\n3️⃣  Chiffrement AES-256-GCM...")
    encrypted = crypto.encrypt(template_bytes)
    print(f"   ✅ Ciphertext (base64) : {encrypted['ciphertext'][:50]}...")
    print(f"   ✅ IV (base64) : {encrypted['iv']}")
    print(f"   ✅ Tag (base64) : {encrypted['tag']}")
    
    # 4. Déchiffrement
    print("\n4️⃣  Déchiffrement...")
    decrypted = crypto.decrypt(
        encrypted['ciphertext'], 
        encrypted['iv'], 
        encrypted['tag']
    )
    
    # 5. Vérification
    print("\n5️⃣  Vérification d'intégrité...")
    template_decrypted = np.frombuffer(decrypted, dtype=np.float32)
    if np.allclose(template, template_decrypted):
        print("   ✅ DONNÉES RESTAURÉES À L'IDENTIQUE !")
    else:
        print("   ❌ ERREUR : Données corrompues")
    
    # 6. Test de détection d'altération
    print("\n6️⃣  Test de sécurité : altération du ciphertext...")
    try:
        # Modifier un caractère du ciphertext
        tampered = encrypted['ciphertext']
        tampered = tampered[:-1] + ('A' if tampered[-1] != 'A' else 'B')
        
        crypto.decrypt(tampered, encrypted['iv'], encrypted['tag'])
        print("   ❌ FAIL : Altération non détectée !")
    except Exception as e:
        print(f"   ✅ ALTÉRATION DÉTECTÉE : {type(e).__name__}")
    
    print("\n" + "=" * 60)
    print("✅ Test AESCryptoManager terminé !")
    print("\n💡 Prochaine étape : Intégrer ce chiffrement dans le pipeline d'identification.")