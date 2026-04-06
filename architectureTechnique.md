# 2. ARCHITECTURE TECHNIQUE

## 2.1 Conception d'Ensemble

### Architecture Fonctionnelle (Macro View)


COUCHE ACQUISITION 
  (Dataset CASIA-B / Vidéos maison)

COUCHE PRÉTRAITEMENT 
  (OpenCV, Extraction silhouettes, GEI)

COUCHE EXTRACTION CARACTÉRISTIQUES 
  (Template Matching / CNN simple) 

COUCHE STOCKAGE SÉCURISÉ 
  (JSON chiffré + AES-256-GCM + Clés externes)  


COUCHE AUTHENTIFICATION  
  (API FastAPI + JWT + RBAC - Phase 3.1)






> **Source** : Conforme à la Section 4.2 du cahier des charges (Layered Architecture)

### Flux de Données Détaillé

| Étape | Entrée | Traitement | Sortie | Fichier Source |
|-------|--------|-----------|--------|---------------|
| 1. Lecture vidéo | Fichier `.mp4` | `cv2.VideoCapture` | Frames RGB | `gait_preprocessor.py` |
| 2. Niveaux de gris | Frame RGB | `cv2.cvtColor(..., GRAY)` | Image grayscale | `gait_preprocessor.py` |
| 3. Soustraction fond | Image grayscale | MOG2 Background Subtractor | Masque binaire | `gait_preprocessor.py` |
| 4. Nettoyage | Masque binaire | Morphologie (OPEN/CLOSE) | Silhouette propre | `gait_preprocessor.py` |
| 5. GEI | Liste silhouettes | Moyenne temporelle | Image GEI 64×64 | `gait_preprocessor.py` |
| 6. Vecteur | GEI 64×64 | Resize 16×16 + Flatten | Vecteur 256D float32 | `feature_extractor.py` |
| 7. Chiffrement | Vecteur 256D | AES-256-GCM + IV unique | JSON chiffré | `crypto_manager.py` |
| 8. Stockage | JSON chiffré | Écriture disque | `Sujet_XX_encrypted.json` | `secure_storage.py` |
| 9. Matching | Vecteur requête | Similarité cosinus | Score + ID ou INCONNU | `matching.py` |

---

## 2.2 Choix Technologiques (Justifiés)

### Stack Technique Principale

| Technologie | Version | Justification | Alternative Écartée | Référence PDF |
|-------------|---------|---------------|---------------------|---------------|
| **Python** | 3.8+ | Écosystème AI mature, lisibilité, multi-plateforme | C++ (trop complexe pour académique) | Section 2.3 |
| **OpenCV** | 4.9.0 | Standard industrie pour traitement vidéo, MOG2 natif | PIL/Pillow (moins de fonctions vidéo) | Section 4.2 |
| **NumPy** | 1.26+ | Performance calcul matriciel, intégration OpenCV | Listes Python (100x plus lent) | Section 4.2 |
| **cryptography** | 42.0+ | AES-256-GCM natif, bien maintenu, documentation claire | PyCrypto (obsolète, non sécurisé) | Section 4.3 |
| **FastAPI** | 0.110+ | Performance async, documentation auto, type hints | Flask (moins performant, plus verbeux) | Section 4.2 |
| **PostgreSQL** | 15+ | pgcrypto natif, robustesse, conformité entreprise | SQLite (moins de fonctions sécurité) | Section 4.3 |

### Justification des Choix Critiques

#### Pourquoi OpenCV pour le prétraitement ?
```python
# Extrait de src/preprocessing/gait_preprocessor.py
self.bg_subtractor = cv2.createBackgroundSubtractorMOG2(
    history=200, varThreshold=16.0, detectShadows=False
)



✅ MOG2 intégré : Pas besoin de bibliothèque externe pour la soustraction d'arrière-plan
✅ Performance CPU : Optimisé C++ sous le capot, compatible avec contrainte "CPU only" (Section 2.3)
✅ Flexibilité : Paramètres history et varThreshold ajustables selon les conditions d'éclairage




Pourquoi AES-256-GCM pour le chiffrement ?

# Extrait de src/security/crypto_manager.py
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
self.aesgcm = AESGCM(self.key)  # Clé 32 bytes = 256 bits

✅ Confidentialité + Intégrité : GCM chiffre ET authentifie les données (détection d'altération)
✅ Conformité RGPD Art. 32 : "Chiffrement des données personnelles" explicitement requis
✅ IV unique : os.urandom(12) garantit un vecteur d'initialisation différent à chaque encryption


Pourquoi Template Matching (Niveau 1) ?
✅ Simplicité pédagogique : Compréhension aisée du pipeline sans complexité DL
✅ Performance suffisante : Score 0.8465 > seuil 0.75 pour identification correcte
✅ Conforme Section 9 : "Template matching if deep learning too complex"


2.3 Modèle AI (Performances + Analyse de Biais)
Architecture du Modèle (Niveau 1 - Template Matching)

[GEI 64×64] 
     │
     ▼
[Redimensionnement 16×16]  ← Réduction bruit + dimensionnalité
     │
     ▼
[Flatten + Normalisation]  ← Vecteur 256D float32, valeurs [0, 1]
     │
     ▼
[Similarité Cosinus]       ← score = (A·B) / (‖A‖×‖B‖)
     │
     ▼
[Comparaison au seuil]     ← Si score ≥ 0.75 → IDENTIFIÉ


Implémentation Clé

# src/models/feature_extractor.py
def extract(self, gei_image: np.ndarray) -> np.ndarray:
    # 1. Réduction dimensionnalité (64×64 → 16×16)
    resized_gei = cv2.resize(gei_image, self.template_size, interpolation=cv2.INTER_AREA)
    
    # 2. Flatten + normalisation
    feature_vector = resized_gei.flatten().astype(np.float32) / 255.0
    return feature_vector

# src/models/matching.py
def cosine_similarity(self, vector_a: np.ndarray, vector_b: np.ndarray) -> float:
    dot_product = np.dot(vector_a, vector_b)
    norm_a = np.linalg.norm(vector_a)
    norm_b = np.linalg.norm(vector_b)
    return float(dot_product / (norm_a * norm_b)) if norm_a * norm_b > 0 else 0.0



📁 Pipeline Gait Recognition - Extraction & Matching
│
└── 🔬 1. EXTRACTION DES CARACTÉRISTIQUES (feature_extractor.py)
    │
    ├── 📥 Entrée : GEI (64×64 pixels)
    │   └── └── numpy.ndarray, valeurs [0-255]
    │
    ├── 🧹 Étape 1 : Redimensionnement spatial
    │   ├── 📄 src/models/feature_extractor.py
    │   │   └── def extract()
    │   │       └── cv2.resize(gei_image, (16,16), INTER_AREA)
    │   │
    │   └── 📊 Résultat : 64×64 → 16×16 pixels
    │       └── └── Réduction de 4096 à 256 pixels
    │
    ├── 🔄 Étape 2 : Flatten (vectorisation)
    │   ├── 📄 src/models/feature_extractor.py
    │   │   └── resized_gei.flatten()
    │   │
    │   └── 📊 Résultat : Matrice 16×16 → Vecteur 256×1
    │
    └── 📐 Étape 3 : Normalisation
        ├── 📄 src/models/feature_extractor.py
        │   └── .astype(np.float32) / 255.0
        │
        └── 📊 Résultat : Valeurs [0-255] → [0.0 - 1.0]
            └── └── Vecteur final (256 dimensions normalisé)

│
│
└── 🎯 2. CALCUL DE SIMILARITÉ (matching.py)
    │
    ├── 📥 Entrées
    │   ├── Vecteur A (Probe) → personne à identifier
    │   └── Vecteur B (Gallery) → référence en base
    │
    ├── 🧮 Étape 1 : Produit scalaire
    │   ├── 📄 src/models/matching.py
    │   │   └── def cosine_similarity()
    │   │       └── dot_product = np.dot(vector_a, vector_b)
    │   │
    │   └── 📐 Formule : Σ(Aᵢ × Bᵢ) pour i = 1 à 256
    │
    ├── 📏 Étape 2 : Calcul des normes
    │   ├── 📄 src/models/matching.py
    │   │   ├── norm_a = np.linalg.norm(vector_a)
    │   │   └── norm_b = np.linalg.norm(vector_b)
    │   │
    │   └── 📐 Formule : √(Σ(Aᵢ²))
    │
    ├── ⚖️ Étape 3 : Division
    │   ├── 📄 src/models/matching.py
    │   │   └── dot_product / (norm_a * norm_b)
    │   │
    │   └── 🛡️ Sécurité : Vérification norm_a * norm_b > 0
    │       └── └── Évite division par zéro
    │
    └── 📊 Résultat final
        ├── 📄 src/models/matching.py
        │   └── return float(score)
        │
        └── 🎯 Score S ∈ [0, 1]
            │
            ├── S = 1.0  → ✅ Vecteurs identiques (même personne)
            ├── S = 0.94 → ✅ Très similaire (matching validé)
            ├── S = 0.50 → ⚠️ Similitude partielle
            └── S = 0.0  → ❌ Complètement différent






Analyse de Biais (Préliminaire - Phase 2.1)

📁 GESTION DES BIAIS - ÉVALUATION & MITIGATION
│
├── 👥 1. BIAIS DE GENRE
│   │
│   ├── 📊 Évaluation actuelle
│   │   └── Dataset équilibré (3H / 2F simulé)
│   │       └── └── Ratio H:F = 60:40
│   │
│   ├── ✅ Mesures implémentées
│   │   └── 📄 docs/dataset_statistics.md
│   │       └── Documentation des proportions
│   │           ├── -- "3 hommes, 2 femmes"
│   │           └── -- Tracking des distributions
│   │
│   └── 🚀 Améliorations futures (Phase 3.2)
│       └── Analyse FAR/FRR par groupe
│           ├── FAR (False Acceptance Rate) par genre
│           ├── FRR (False Rejection Rate) par genre
│           └── 🔜 Seuils différenciés si nécessaire
│
│
├── 🚶 2. BIAIS D'ANGLE DE MARCHE
│   │
│   ├── 📊 Évaluation actuelle
│   │   └── 3 séquences par sujet
│   │       ├── 1. Marche normale
│   │       ├── 2. Marche rapide (fast)
│   │       └── 3. Marche à 45°
│   │
│   ├── ✅ Mesures implémentées
│   │   └── 📄 src/preprocessing/augmentation.py
│   │       └── Augmentation artificielle
│   │           └── skip_frames(param)
│   │               └── Génère variations temporelles
│   │
│   └── 🚀 Améliorations futures (Phase 3.2)
│       └── Dataset multi-angles enrichi
│           ├── 🔜 Ajout angles : 0°, 30°, 60°, 90°
│           └── 🔜 Acquisition nouvelles séquences
│
│
├── 👕 3. BIAIS DE VÊTEMENTS
│   │
│   ├── 📊 Évaluation actuelle
│   │   └── Non contrôlé
│   │       └── Dataset maison (conditions réelles)
│   │           ├── Tenues variées
│   │           └── Pas de standardisation
│   │
│   ├── ✅ Mesures implémentées
│   │   └── 📄 src/preprocessing/silhouette.py
│   │       └── Silhouette binaire
│   │           ├── Segmentation corps
│   │           └── └── Atténue impact textile/couleurs
│   │
│   └── 🚀 Améliorations futures (Phase 3.2)
│       └── Standardisation conditions capture
│           ├── 🔜 Protocole tenues de référence
│           └── 🔜 Normalisation texture
│
│
├── 📅 4. BIAIS D'ÂGE
│   │
│   ├── 📊 Évaluation actuelle
│   │   └── Groupe homogène (~22 ans)
│   │       └── Population : étudiants
│   │           ├── Faible variance
│   │           └── └── Âge moyen = 22 ans ± 2 ans
│   │
│   ├── ✅ Mesures implémentées
│   │   └── 📄 README.md
│   │       └── Limitation scope académique
│   │           └── -- "Validé sur population jeune"
│   │               └── Mention claire dans documentation
│   │
│   └── 🚀 Améliorations futures (Phase 3.2)
│       └── Extension à tranches d'âge multiples
│           ├── 🔜 Enfants (5-12 ans)
│           ├── 🔜 Adultes (30-50 ans)
│           ├── 🔜 Seniors (65+ ans)
│           └── 🔜 Acquisition dataset diversifié
│
│
└── 💡 5. BIAIS D'ÉCLAIRAGE
    │
    ├── 📊 Évaluation actuelle
    │   └── Conditions variables
    │       ├── Couloir (lumière naturelle)
    │       └── Bureau (lumière artificielle)
    │           └── Intensités et ombres variables
    │
    ├── ✅ Mesures implémentées
    │   └── 📄 src/preprocessing/background_subtraction.py
    │       ├── MOG2 adaptatif
    │       │   └── S'adapte aux changements luminosité
    │       │
    │       └── Seuil morphologique
    │           └── Filtrage post-traitement
    │               └── Nettoyage artefacts
    │
    └── 🚀 Améliorations futures (Phase 3.2)
        └── Prétraitement normalisation luminosité
            ├── 🔜 Histogram equalization (CLAHE)
            ├── 🔜 Gamma correction automatique
            └── 🔜 Normalisation illumination globale
            




Extrait de Code : Chiffrement AES-256-GCM

# src/security/crypto_manager.py (extrait vérifiable)
def encrypt(self, plaintext: Union[bytes, str], associated_data: bytes = None) -> dict:
    """Chiffre des données avec AES-256-GCM."""
    if isinstance(plaintext, str):
        plaintext = plaintext.encode('utf-8')
    
    iv = os.urandom(12)  # ✅ IV unique pour chaque encryption
    ciphertext = self.aesgcm.encrypt(iv, plaintext, associated_data)
    
    # Séparation ciphertext/tag pour stockage JSON
    tag = ciphertext[-16:]  # ✅ Tag d'authentification GCM
    actual_ciphertext = ciphertext[:-16]
    
    return {
        'ciphertext': base64.b64encode(actual_ciphertext).decode('utf-8'),
        'iv': base64.b64encode(iv).decode('utf-8'),
        'tag': base64.b64encode(tag).decode('utf-8')  # ✅ Preuve d'intégrité
    }



Séparation des Données (Privacy by Design - Section 4.3)

📁 ARCHITECTURE DE STOCKAGE & PROTECTION DES DONNÉES
│
├── 🆔 1. IDENTITÉ CIVILE
│   │
│   ├── 💾 Stockage actuel (Prototype)
│   │   └── 📁 data/raw/Sujet_{NN}/
│   │       ├── Sujet_01/
│   │       ├── Sujet_02/
│   │       ├── Sujet_03/
│   │       └── └── Nom réel exposé (fichiers bruts)
│   │
│   ├── 🗄️ Stockage production (SQL)
│   │   └── 📄 Table users
│   │       └── Colonne pseudonyme UNIQUE
│   │           ├── user_id (PK)
│   │           ├── pseudonym (e.g., "P_001")
│   │           └── └── Aucun lien direct avec identité
│   │
│   └── 🛡️ Protection
│       └── Pseudonymisation
│           ├── 🔐 Niveau : Moyen
│           ├── 📍 Application : Dès ingestion
│           └── 🔜 Amélioration : Anonymisation complète
│
│
├── 🔬 2. TEMPLATES BIOMÉTRIQUES
│   │
│   ├── 💾 Stockage actuel (Prototype)
│   │   └── 📁 data/templates/Sujet_{NN}_encrypted.json
│   │       ├── Sujet_01_encrypted.json
│   │       ├── Sujet_02_encrypted.json
│   │       └── └── Structure JSON chiffrée
│   │
│   ├── 🗄️ Stockage production (SQL)
│   │   └── 📄 Table biometric_templates
│   │       ├── template_id (PK)
│   │       ├── user_id (FK → users)
│   │       ├── encrypted_blob (BYTEA/BLOB)
│   │       ├── algorithm_version (VARCHAR)
│   │       └── created_at (TIMESTAMP)
│   │
│   └── 🛡️ Protection
│       └── Chiffrement AES-256
│           ├── 🔐 Niveau : Élevé
│           ├── 📍 Implémentation : src/security/crypto_manager.py
│           │   └── def encrypt_template()
│           │       └── AES-256-GCM
│           │
│           └── 🔑 Gestion clés : HSM / Vault (production)
│
│
└── 📜 3. LOGS D'ACCÈS
    │
    ├── 💾 Stockage actuel (Prototype)
    │   ├── Console (stdout)
    │   │   └── print("[INFO] Accès template Sujet_01")
    │   │
    │   └── 📄 Fichier texte
    │       └── logs/access.log
    │           ├── [2025-01-15 10:23:45] Accès user_01
    │           └── └── Format texte brut non structuré
    │
    ├── 🗄️ Stockage production (SQL)
    │   └── 📄 Table access_logs
    │       ├── log_id (PK)
    │       ├── user_id (FK)
    │       ├── action (VARCHAR)
    │       ├── timestamp (TIMESTAMP)
    │       ├── ip_address (INET)
    │       └── cryptographic_hash (VARCHAR) ← Intégrité
    │
    └── 🛡️ Protection
        ├── Horodatage
        │   └── ⏱️ TIMESTAMP avec timezone UTC
        │       └── Non falsifiable (DB niveau serveur)
        │
        └── Intégrité
            └── 🔐 HMAC / Hash chaîné
                ├── Chaque log hashé avec précédent
                └── └── Détection de modification



Schéma SQL de Production (Documenté)

-- docs/init_database.sql (extrait)
-- Table des utilisateurs (identités pseudonymisées)
CREATE TABLE users (
    user_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    pseudonym VARCHAR(50) UNIQUE NOT NULL,  -- Ex: "Sujet_01"
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- Table des templates biométriques (DONNÉES SENSIBLES - séparée)
CREATE TABLE biometric_templates (
    template_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID NOT NULL REFERENCES users(user_id) ON DELETE CASCADE,
    encrypted_vector BYTEA NOT NULL,  -- ✅ Vecteur chiffré AES-256
    iv BYTEA NOT NULL,                -- ✅ Vecteur d'initialisation
    tag BYTEA NOT NULL,               -- ✅ Tag d'authentification GCM
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP
);

-- Table des logs (traçabilité AI Act Art. 12)
CREATE TABLE access_logs (
    log_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID REFERENCES users(user_id),
    action VARCHAR(50) NOT NULL,      -- "ENROLL", "IDENTIFY", "FAILED"
    timestamp TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    success BOOLEAN DEFAULT FALSE
);



Matrice de Traçabilité Sécurité (DPIA ↔ Code)

📁 CONFORMITÉ DPIA & RGPD - PREUVES TECHNIQUES
│
├── 🔐 1. CHIFFREMENT AES-256 DES TEMPLATES
│   │
│   ├── 📋 Engagement DPIA
│   │   └── "Chiffrement AES-256 des templates biométriques"
│   │
│   ├── 💻 Preuve Technique
│   │   └── 📄 src/security/crypto_manager.py
│   │       └── def encrypt() → AESCryptoManager.encrypt()
│   │           ├── 📍 Lignes 45-60
│   │           └── ✅ Implémentation AES-256-GCM
│   │
│   └── 📑 Section PDF
│       └── Chapitres 4.3 & 5.1
│
│
├── 🔑 2. CLÉS STOCKÉES SÉPARÉMENT DES DONNÉES
│   │
│   ├── 📋 Engagement DPIA
│   │   └── "Clés de chiffrement stockées séparément des données"
│   │
│   ├── 💻 Preuve Technique
│   │   └── 📄 src/security/secure_storage.py
│   │       └── Fichier master.key externe
│   │           ├── 📍 Ligne 22
│   │           └── ✅ Isolation clés / données
│   │
│   └── 📑 Section PDF
│       └── Chapitre 4.3
│
│
├── 🎲 3. IV UNIQUE À CHAQUE ENCRYPTION
│   │
│   ├── 📋 Engagement DPIA
│   │   └── "IV (vecteur d'initialisation) unique par encryption"
│   │
│   ├── 💻 Preuve Technique
│   │   └── 📄 src/security/crypto_manager.py
│   │       └── os.urandom(12) dans encrypt()
│   │           ├── 📍 Ligne 52
│   │           └── ✅ Nonce 96 bits (GCM standard)
│   │
│   └── 📑 Section PDF
│       └── Chapitre 5.1 (Art. 32 RGPD)
│
│
├── 🔍 4. DÉTECTION D'ALTÉRATION DES DONNÉES
│   │
│   ├── 📋 Engagement DPIA
│   │   └── "Détection d'altération / falsification des templates"
│   │
│   ├── 💻 Preuve Technique
│   │   └── 📄 src/security/crypto_manager.py
│   │       └── Tag GCM vérifié dans decrypt()
│   │           ├── 📍 Ligne 75
│   │           └── ✅ Authenticated Encryption (AEAD)
│   │
│   └── 📑 Section PDF
│       └── Chapitre 5.2 (AI Act Art. 15)
│
│
├── 🚫 5. EXCLUSION GIT DES CLÉS
│   │
│   ├── 📋 Engagement DPIA
│   │   └── "Exclusion des clés et données sensibles du versioning"
│   │
│   ├── 💻 Preuve Technique
│   │   └── 📄 .gitignore
│   │       └── data/keys/ (ligne 4)
│   │           ├── 📍 Ligne 4
│   │           └── ✅ master.key, *.pem exclus
│   │
│   └── 📑 Section PDF
│       └── Chapitre 5.1
│
│
└── 📝 6. LOGS HORODATÉS POUR TRACABILITÉ
    │
    ├── 📋 Engagement DPIA
    │   └── "Logs horodatés pour traçabilité des accès"
    │
    ├── 💻 Preuve Technique
    │   └── 📄 sql/init_database.sql
    │       └── Table access_logs avec TIMESTAMP
    │           ├── 📍 Lignes 25-32
    │           └── ✅ Audit trail complet
    │
    └── 📑 Section PDF
        └── Chapitre 5.2 (AI Act Art. 12)




