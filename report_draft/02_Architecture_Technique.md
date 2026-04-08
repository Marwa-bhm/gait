# 2. ARCHITECTURE TECHNIQUE

## 2.1 Conception d'Ensemble

### Architecture Fonctionnelle (Macro View)

*****************************************************


### Architecture en Couches (Detailed View)
| Couche | Composants | Technologies |
|--------|-----------|--------------|
| 1. Acquisition | Dataset CASIA-B / vidéos maison | OpenCV, cv2.VideoCapture |
| 2. Prétraitement | Extraction silhouettes, normalisation | OpenCV, NumPy, MOG2 |
| 3. Extraction Features | Vecteur biométrique 256D | NumPy, Template Matching |
| 4. Stockage | Base de templates chiffrés | JSON + AES-256-GCM |
| 5. Authentification | API de vérification | FastAPI (prévu Phase 3.1) |
| 6. Sécurité | Chiffrement, logs | cryptography, OpenSSL |

## 2.2 Choix Technologiques (Justifiés)

| Technologie | Version | Justification | Alternative Écartée |
|-------------|---------|---------------|---------------------|
| Python | 3.8+ | Écosystème AI mature, lisibilité | C++ (trop complexe) |
| OpenCV | 4.x | Standard industrie pour traitement vidéo | PIL (moins de fonctions vidéo) |
| NumPy | 1.26+ | Performance calcul numérique | Listes Python (trop lent) |
| Cryptography | 42.x | AES-256-GCM natif, bien maintenu | PyCrypto (obsolète) |
| FastAPI | 0.110+ | Performance, documentation auto | Flask (moins performant) |
| PostgreSQL | 15+ | pgcrypto natif, robustesse | SQLite (moins de fonctions sécurité) |

## 2.3 Modèle AI (Performances + Analyse de Biais)

### Architecture du Modèle
**Niveau de complexité** : Niveau 1-2 (Template Matching + statistiques)

**Pipeline de traitement :**
1. **Extraction silhouettes** : Background Subtraction (MOG2)
2. **Génération GEI** : Gait Energy Image (moyenne temporelle)
3. **Normalisation** : Redimensionnement 64×64 pixels
4. **Extraction vecteur** : Flatten + normalisation → 256D
5. **Matching** : Similarité cosinus avec seuil 0.75

### Métriques de Performance (Phase 2.1.4)
| Métrique | Valeur | Objectif | Statut |
|----------|--------|----------|--------|
| Temps d'exécution | 2.31s | < 2s | ⚠️ Acceptable académique |
| Score similarité (même personne) | 0.8465 | > 0.75 | ✅ Validé |
| Score similarité (personnes différentes) | < 0.75 | < 0.75 | ✅ Validé |
| Nombre de sujets testés | 5 | ≥ 5 | ✅ Validé |
| Dimensions vecteur | 256D | 128-256D | ✅ Validé |

### Analyse de Biais (Préliminaire)
| Type de Biais | Évaluation | Mesures de Mitigation |
|--------------|-----------|----------------------|
| Genre | Dataset équilibré (à compléter) | Analyse FAR/FRR par groupe (Phase 3.2) |
| Angle de marche | 3 séquences par sujet (normal, fast, angle) | Augmenter la diversité des angles |
| Vêtements | Non contrôlé dans le dataset maison | Standardiser les conditions de capture |
| Âge | Groupe homogène (étudiants) | Étendre à plusieurs tranches d'âge |


### 2.3.1.4 Intégration de Local Binary Patterns (LBP)

Pour améliorer la robustesse aux variations d'éclairage (bias documenté en Section 2.3.2),
le système intègre des **Local Binary Patterns (LBP)** en complément des features GEI brutes.

**Justification technique :**
- **LBP** encode les motifs de texture locale en comparant chaque pixel avec ses voisins
- **Robustesse** : Invariant aux changements de luminosité globale (Ojala et al., 2002)
- **Complexité** : O(n) par pixel, compatible avec contrainte "CPU only" (Section 2.3 PDF)

**Implémentation :**
```python
# Extrait de src/models/feature_extractor.py
lbp_image = local_binary_pattern(resized_gei, P=8, R=1, method='uniform')
lbp_histogram = np.histogram(lbp_image.ravel(), bins=59, density=True)
feature_vector = np.concatenate([gei_vector, lbp_vector])  # 315D total

## 2.4 Implémentation Sécurité

### Chiffrement des Templates (RGPD Art. 32)
| Mesure | Implémentation | Preuve Technique |
|--------|---------------|------------------|
| Algorithme | AES-256-GCM | `src/security/crypto_manager.py` |
| Mode | GCM (authentifié) | Tag d'intégrité inclus |
| Clé | 32 bytes (256 bits) | `os.urandom(32)` |
| Stockage clé | Fichier externe `master.key` | `data/keys/master.key` |
| Exclusion Git | `.gitignore` configuré | Ligne: `data/keys/` |

### Séparation des Données (Privacy by Design)
| Type de Donnée | Stockage | Protection |
|---------------|----------|------------|
| Identité civile | Table `users` (SQL) | Pseudonymisation (Sujet_01) |
| Templates biométriques | Table `biometric_templates` | Chiffrement AES-256 |
| Logs d'accès | Table `access_logs` | Horodatage + intégrité |

### Preuve Technique : Extrait de Code
```python
# src/security/crypto_manager.py (extrait)
class AESCryptoManager:
    def __init__(self, key: Union[bytes, str, None] = None):
        if key is None:
            self.key = self.generate_key()  # 32 bytes = 256 bits
        self.aesgcm = AESGCM(self.key)
    
    def encrypt(self, plaintext: Union[bytes, str]) -> dict:
        iv = os.urandom(12)  # IV unique pour chaque encryption
        ciphertext = self.aesgcm.encrypt(iv, plaintext, None)
        return {'ciphertext': base64.b64encode(ciphertext).decode()}







