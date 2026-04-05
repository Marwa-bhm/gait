## 1.1 Finalités du Traitement

### Finalité Principale
- **Objectif** : Développement d'un prototype académique de reconnaissance biométrique par la démarche (Gait Recognition).
- **Contexte** : Projet de recherche aligné avec l'initiative européenne PopEye (Horizon Europe).
- **Usage** : Uniquement à des fins de démonstration technique et d'analyse de conformité (RGPD/AI Act).

### Finalités Secondaires
-  Analyse des performances algorithmiques (FAR/FRR/EER) : Calcul et suivi des indicateurs FAR (False Acceptance Rate), FRR (False Rejection Rate) et EER (Equal Error Rate) afin d’évaluer la fiabilité du système en environnement contrôlé.

-   Étude des biais potentiels du modèle (genre, angle, vitesse): Analyse des variations de performance selon l’angle de capture, la vitesse de déambulation et le genre, conformément aux exigences de l’AI Act (Article 10 – données de formation non biaisées).

-   Validation des mesures de sécurité (chiffrement AES-256) : Test de la robustesse du chiffrement AES-256 et vérification de l’absence d’accès non autorisé aux templates biométriques.

- Optimisation du pseudonymat : Évaluation de l’efficacité des techniques de pseudonymisation (ex. hachage salé des identifiants) pour prévenir le recoupement inter-bases.

- Simulation d’exercice de droit des personnes : Mise en œuvre contrôlée des droits d’accès, de rectification et d’effacement à des fins de démonstration du respect du RGPD (articles 15–17).

- Génération de métriques d’explicabilité : Production de scores de confiance et de cartes d’attention (explainability maps) pour répondre à l’exigence de transparence prévue par l’AI Act (systèmes à haut risque).

- Analyse du cycle de vie des données : Mesure des durées de conservation effectives (max 30 jours) et déclenchement automatique des routines de suppression – pour prouver la conformité au principe de minimisation.

### Exclusions Explicites (Ce que le système NE FAIT PAS)
- ❌ Pas de surveillance de masse ou de suivi en temps réel.
- ❌ Pas de prise de décision automatisée impactant les droits des personnes.
- ❌ Pas de partage des données avec des tiers ou publication en open data.
- ❌ Pas d'utilisation commerciale ou opérationnelle.




## 1.2 Catégories de Données Traitées

### Données Biométriques (Catégorie Spéciale - RGPD Art. 9)
| Type de donnée | Format | Sensibilité | Mesure de protection |
|---------------|--------|-------------|---------------------|
| Vecteur de démarche | numpy array (256D, float32) | 🔴 Élevée | Chiffrement AES-256-GCM |
| Silhouette extraite | Image binaire (64x64) | 🟡 Moyenne | Traitement en RAM uniquement |
| GEI (Gait Energy Image) | Image normalisée (64x64) | 🟡 Moyenne | Non stockée, générée à la volée |

### Données Techniques (Non-biométriques)
| Type de donnée | Format | Usage | Rétention |
|---------------|--------|-------|-----------|
| Identifiant technique | String (ex: "Sujet_01") | Liaison template/utilisateur | Durée du projet |
| Logs d'authentification | JSON timestampé | Traçabilité (AI Act Art. 12) | 30 jours |
| Métadonnées vidéo | CSV (angle, condition) | Analyse de performance | Durée du projet |

### Données EXCLUES (Principe de Minimisation - RGPD Art. 5)
- ❌ Visages ou traits faciaux (aucune extraction faciale)
- ❌ Noms, prénoms, adresses (pseudonymisation stricte)
- ❌ Données de localisation GPS ou temporelles précises
- ❌ Données de santé ou autres catégories spéciales








## 1.3 Base Légale (RGPD Article 9)

### Base Principale : Recherche Scientifique (Art. 9.2.j)
> *"Le traitement est nécessaire à des fins de recherche scientifique [...] moyennant les garanties appropriées"*

**Justification** :
- ✅ Projet académique dans le cadre d'un cursus universitaire (TEKUP)
- ✅ Objectif de contribution à la recherche européenne (PopEye/Horizon Europe)
- ✅ Mesures de protection : pseudonymisation, chiffrement, accès restreint

### Garanties Appliquées (Art. 9.4)
| Garantie | Implémentation Technique |
|----------|-------------------------|
| Pseudonymisation | Identifiants techniques (Sujet_01) vs identité civile |
| Chiffrement | AES-256-GCM pour les templates au repos |
| Limitation d'accès | Authentification JWT + RBAC (Phase 3.1) |
| Minimisation | Stockage de vecteurs uniquement, pas d'images brutes |

### Consentement (Pour le mini-dataset maison)
> Pour les vidéos filmées en interne (5 personnes) :
- ✅ Consentement oral explicite recueilli avant l'enregistrement
- ✅ Information claire sur l'usage académique et la suppression post-projet
- ✅ Droit de retrait exercable à tout moment (suppression immédiate des données)

***********************************************************************************************
***********************************************************************************************
***********************************************************************************************

📁 Projet Gait Recognition
│ 
├── 🔐 1. CONFIDENTIALITÉ (RGPD Art.32)
│   │
│   ├── ✅ Chiffrement AES-256-GCM
│   │   └── 📄 src/security/crypto_manager.py
│   │       ├── class AESCryptoManager
│   │       └── def encrypt() → ligne 47
│   │
│   ├── ✅ Clés stockées séparément
│   │   └── 📄 data/keys/master.key
│   │       └── chargé par SecureTemplateStorage → ligne 23
│   │
│   ├── ✅ Clés exclues du Git
│   │   └── 📄 .gitignore
│   │       └── ligne 12: data/keys/
│   │
│   └── ✅ Intégrité (tag GCM)
│       └── 📄 src/security/crypto_manager.py
│           └── def decrypt() → ligne 67 (exception si tag invalide)
│
├── 📉 2. MINIMISATION (RGPD Art.5)
│   │
│   ├── ✅ Uniquement vecteurs (pas d'images)
│   │   └── 📄 src/security/secure_storage.py
│   │       └── def save_template() → JSON chiffré, pas de vidéo
│   │
│   ├── ✅ Silhouettes en mémoire
│   │   └── 📄 src/preprocessing/gait_preprocessor.py
│   │       └── def extract_silhouettes() → List[np.ndarray] locale
│   │
│   └── ✅ Réduction dimensionnelle
│       └── 📄 src/models/feature_extractor.py
│           └── template_size=(16,16) → 64x64 → 256D
│
├── 🕵️ 3. PSEUDONYMISATION (RGPD Art.25)
│   │
│   ├── ✅ Identifiants techniques
│   │   └── 📁 data/raw/Sujet_01/ (pas de noms civils)
│   │
│   └── ✅ Tables séparées
│       └── 📄 docs/init_database.sql
│           ├── CREATE TABLE users
│           └── CREATE TABLE biometric_templates
│
└── 📝 4. TRACABILITÉ (AI Act Art.12 & 15)
    │
    ├── ✅ Journalisation des accès
    │   └── 📄 docs/init_database.sql
    │       └── CREATE TABLE access_logs
    │
    ├── ✅ Tests de précision
    │   └── 📄 src/utils/pipeline_integration_test.py
    │
    └── ✅ Temps réponse < 2s
        └── 📄 pipeline_integration_test.py
            └── print(f"⏱️ Temps total : {elapsed:.2f}s")


***********************************************************************************************
***********************************************************************************************
***********************************************************************************************

## 2.1 Nécessité du Traitement Biométrique

### Objectif du Projet
- **Finalité** : Développer un prototype de reconnaissance biométrique respectueux de la vie privée.
- **Contexte** : Recherche académique alignée avec PopEye (Horizon Europe).
- **Besoin** : Identifier des individus à distance sans interaction directe.

### Pourquoi la Biométrie est Nécessaire
| Alternative | Pourquoi Insuffisante | Pourquoi Biométrie Nécessaire |
|-------------|----------------------|------------------------------|
| Authentification par mot de passe | Nécessite interaction active, vulnérable au phishing | Identification passive à distance |
| Badge RFID / Carte d'accès | Peut être perdu, volé, partagé | Inhérent à la personne (non transférable) |
| Reconnaissance faciale | Très intrusif, capture traits du visage, controversé éthiquement | Moins intrusif, silhouette suffisante |
| **Reconnaissance de la démarche** | ✅ **Solution retenue** | Distance + Moins intrusif + Valeurs européennes |

### Justification Spécifique : Pourquoi la Démarche (Gait) ?
1. **Distance** : Identification possible sans coopération du sujet (Section 1.1 PDF)
2. **Moins Intrusif** : Pas besoin de traits faciaux haute résolution (Section 1.1 PDF)
3. **Souveraineté Européenne** : Alternative éthique aux systèmes faciaux déployés ailleurs (Section 1.1 PDF)
4. **Accessibilité** : Fonctionne avec matériel standard (CPU only, Section 2.3 PDF)

### Preuve Technique de Nécessité
> *"La nécessité est démontrée par l'architecture technique : le système extrait uniquement des silhouettes (pas de visages), génère des vecteurs mathématiques (pas d'images brutes), et chiffre les templates (AES-256). Aucune méthode non-biométrique ne permettrait d'atteindre l'objectif d'identification à distance."*

**Lien vers implémentation** :
- Extraction de silhouettes : `src/preprocessing/gait_preprocessor.py`
- Vecteurs biométriques : `src/models/feature_extractor.py`
- Chiffrement : `src/security/crypto_manager.py`



## 2.2 Alternatives Moins Intrusives Évaluées

### Alternative 1 : Système Non-Biométrique (Badge RFID)
| Critère | Évaluation | Décision |
|---------|-----------|----------|
| Respect vie privée | ✅ Élevé (pas de données corporelles) | |
| Sécurité | ❌ Faible (badge transférable) | ❌ Rejeté |
| Objectif distance | ❌ Nécessite proximité | ❌ Rejeté |
| **Conclusion** | Ne répond pas à l'objectif d'identification à distance | |

### Alternative 2 : Reconnaissance Faciale
| Critère | Évaluation | Décision |
|---------|-----------|----------|
| Respect vie privée | ❌ Faible (traits du visage capturés) | |
| Sécurité | ✅ Élevée | |
| Objectif distance | ✅ Oui | |
| Conformité éthique | ❌ Controversé (Section 1.1 PDF) | ❌ Rejeté |
| **Conclusion** | Trop intrusif, ne respecte pas les valeurs européennes | |

### Alternative 3 : Reconnaissance de la Démarche (Solution Retenue)
| Critère | Évaluation | Décision |
|---------|-----------|----------|
| Respect vie privée | ✅ Moyen (silhouette uniquement) | |
| Sécurité | ✅ Moyen-Élevé (vecteur chiffré) | |
| Objectif distance | ✅ Oui | |
| Conformité éthique | ✅ Aligné PopEye (Section 1.1 PDF) | ✅ **Sélectionné** |
| **Conclusion** | Meilleur compromis objectif / respect vie privée | |

### Justification du Choix Final
> *"La reconnaissance de la démarche a été sélectionnée car elle représente le meilleur équilibre entre : (1) l'objectif technique d'identification à distance, et (2) le respect de la vie privée (pas de traits faciaux, silhouette suffisante). Ce choix est aligné avec les valeurs européennes du projet PopEye (Section 1.1)."*








## 2.3 Proportionnalité du Traitement

### Balance Bénéfices vs Risques
| Bénéfices Attendus | Risques pour la Vie Privée | Mesures de Mitigation |
|-------------------|---------------------------|----------------------|
| Recherche scientifique (contribution académique) | Traitement de données biométriques (Art. 9) | Chiffrement AES-256, pseudonymisation |
| Développement de technologie européenne (souveraineté) | Risque de fuite de données | Clés hors code, .gitignore vérifié |
| Alternative éthique à la reconnaissance faciale | Risque de biais algorithmique | Analyse de biais (Phase 3.2) |
| Formation des étudiants en cybersécurité | Risque d'usage détourné | Usage local uniquement, pas de déploiement réel |

### Test de Proportionnalité (3 questions)
1. **Le traitement contribue-t-il à un objectif légitime ?**
   - ✅ Oui : Recherche scientifique académique (RGPD Art. 9.2.j)

2. **Le traitement est-il nécessaire pour atteindre cet objectif ?**
   - ✅ Oui : Aucune alternative non-biométrique ne permet l'identification à distance

3. **L'atteinte à la vie privée est-elle raisonnable au regard des bénéfices ?**
   - ✅ Oui : Mesures Privacy-by-Design implémentées (chiffrement, minimisation, séparation)

### Conclusion de Proportionnalité
> *"Le traitement est proportionné car : (1) l'objectif est légitime (recherche académique), (2) la biométrie est nécessaire (pas d'alternative équivalente), et (3) les risques sont mitigés par des mesures techniques concrètes (chiffrement, pseudonymisation, stockage local). L'atteinte à la vie privée est minimisée et justifiée par les bénéfices scientifiques."*

### Preuve Technique de Proportionnalité
| Engagement DPIA | Preuve Technique | Fichier |
|----------------|------------------|---------|
| Minimisation des données | Vecteurs 256D uniquement (pas d'images brutes) | `feature_extractor.py` |
| Chiffrement des templates | AES-256-GCM implémenté | `crypto_manager.py` |
| Séparation identité/biométrie | Tables SQL séparées | `docs/init_database.sql` |
| Rétention limitée | Purge après 30 jours (schéma SQL) | `docs/init_database.sql` |






**********************************************************************************************
**********************************************************************************************
**********************************************************************************************
📁 Projet Gait Recognition
│
└── 🚶 2. PROPORTIONNALITÉ & LIMITATION (RGPD Art.5)
    │
    ├── ✅ Moins intrusive que la reconnaissance faciale
    │   └── 📄 src/preprocessing/gait_preprocessor.py
    │       └── def extract_silhouettes()
    │           └── Extraction uniquement → pas de traits faciaux
    │
    ├── ✅ Aucune image brute stockée
    │   └── 📄 src/security/secure_storage.py
    │       └── def save_template()
    │           └── Seuls vecteurs 256D → pas de vidéo/image
    │
    ├── ✅ Données chiffrées au repos
    │   └── 📄 src/security/crypto_manager.py
    │       └── def encrypt()
    │           └── AES-256-GCM appliqué avant écriture disque
    │
    ├── ✅ Rétention limitée à 30 jours
    │   └── 📄 docs/init_database.sql
    │       └── -- Rétention: 30 jours (commentaire politique)
    │
    └── ✅ Usage local uniquement (pas de cloud)
        └── 📄 README.md
            └── Section 9 - Simplifications
                └── Architecture 100% locale

**********************************************************************************************
**********************************************************************************************
**********************************************************************************************




## 3.1 Tableau d'Identification des Risques (RGPD Art. 35.1)

| ID | Risque Identifié | Catégorie | Probabilité | Impact | Niveau | Priorité |
|----|------------------|-----------|-------------|--------|--------|----------|
| R01 | Fuite de données biométriques (vol de templates) | Confidentialité | Faible | Critique | 🔴 Élevé | P1 |
| R02 | Usurpation d'identité (spoofing) | Intégrité | Moyenne | Élevé | 🟠 Moyen | P2 |
| R03 | Biais algorithmique (discrimination) | Équité | Moyenne | Moyen | 🟠 Moyen | P2 |
| R04 | Accès non autorisé à la base de données | Confidentialité | Moyenne | Critique | 🔴 Élevé | P1 |
| R05 | Conservation excessive des données | Conformité | Faible | Moyen | 🟡 Faible | P3 |
| R06 | Altération des logs de traçabilité | Traçabilité | Faible | Élevé | 🟠 Moyen | P2 |
| R07 | Identification erronée (faux positif/négatif) | Précision | Moyenne | Élevé | 🟠 Moyen | P2 |

### Légende des Niveaux
| Niveau | Score | Action Requise |
|--------|-------|----------------|
| 🔴 Élevé | Probabilité × Impact ≥ 8 | Mitigation obligatoire avant déploiement |
| 🟠 Moyen | Score 4-7 | Mitigation recommandée |
| 🟡 Faible | Score 1-3 | Acceptable avec surveillance |

### Méthodologie de Calcul
- **Probabilité** : 1 (Rare) à 5 (Très fréquent)
- **Impact** : 1 (Négligeable) à 5 (Catastrophique)
- **Niveau** = Probabilité × Impact










## 3.2 Analyse Détaillée des Risques Majeurs

### Risque R01 : Fuite de Données Biométriques
| Aspect | Description |
|--------|-------------|
| **Description** | Vol ou exposition accidentelle des templates biométriques stockés |
| **Cause Racine** | Accès non autorisé au serveur, faille de sécurité, erreur humaine |
| **Conséquences** | Usurpation d'identité irréversible (les données biométriques ne changent pas) |
| **Personnes Affectées** | Tous les sujets enregistrés dans la base |
| **Mesures de Mitigation** | Voir Section 3.3 + Preuves Techniques ci-dessous |

#### Preuves Techniques de Mitigation (R01)
| Mesure | Implémentation | Fichier |
|--------|---------------|---------|
| Chiffrement AES-256 | Templates chiffrés au repos | `src/security/crypto_manager.py` |
| Clés hors code | Clé maître dans fichier externe | `data/keys/master.key` |
| Exclusion Git | Clés non commitées | `.gitignore` |
| Mode GCM | Détection d'altération | `crypto_manager.py` (tag) |

---

### Risque R02 : Usurpation d'Identité (Spoofing)
| Aspect | Description |
|--------|-------------|
| **Description** | Tentative de tromper le système avec une fausse démarche (vidéo pré-enregistrée) |
| **Cause Racine** | Absence de détection de vivacité (liveness detection) |
| **Conséquences** | Accès non autorisé par un imposteur |
| **Personnes Affectées** | Système de sécurité, organisation utilisatrice |
| **Mesures de Mitigation** | Voir Section 3.3 + Preuves Techniques ci-dessous |

#### Preuves Techniques de Mitigation (R02)
| Mesure | Implémentation | Fichier |
|--------|---------------|---------|
| Seuil de matching strict | Threshold = 0.75 (ajustable) | `src/models/matching.py` |
| Score de similarité | Cosine similarity avec validation | `matching.py` |
| Logs de tentative | Traçabilité des échecs | `docs/init_database.sql` (access_logs) |
| Future amélioration | Détection de vivacité (Phase 3.2) | À implémenter |

---

### Risque R03 : Biais Algorithmique (Discrimination)
| Aspect | Description |
|--------|-------------|
| **Description** | Le modèle fonctionne moins bien pour certains groupes (genre, âge, morphologie) |
| **Cause Racine** | Dataset non représentatif, features biaisées |
| **Conséquences** | Discrimination indirecte, taux d'erreur inégal |
| **Personnes Affectées** | Groupes sous-représentés dans le dataset |
| **Mesures de Mitigation** | Voir Section 3.3 + Preuves Techniques ci-dessous |

#### Preuves Techniques de Mitigation (R03)
| Mesure | Implémentation | Fichier |
|--------|---------------|---------|
| Dataset diversifié | 5+ personnes avec conditions variées | `data/raw/` (Sujet_01 à 05) |
| Analyse de biais | Métriques FAR/FRR par groupe | Phase 3.2 (à compléter) |
| Transparence | Documentation des limites | Rapport Final Section 4.1 |
| Surveillance humaine | Interface de supervision (mockup) | AI Act Art. 14 |

---

### Risque R04 : Accès Non Autorisé
| Aspect | Description |
|--------|-------------|
| **Description** | Personne non autorisée accède à l'API ou à la base de données |
| **Cause Racine** | Authentification faible, permissions mal configurées |
| **Conséquences** | Exposition des données, modification malveillante |
| **Personnes Affectées** | Tous les utilisateurs du système |
| **Mesures de Mitigation** | Voir Section 3.3 + Preuves Techniques ci-dessous |

#### Preuves Techniques de Mitigation (R04)
| Mesure | Implémentation | Fichier |
|--------|---------------|---------|
| Authentification JWT | Tokens avec expiration | Phase 3.1 (API) |
| RBAC simplifié | Rôles utilisateur définis | Section 4.3 PDF |
| Rate limiting | Protection brute force | Phase 3.1 (API) |
| Logs d'accès | Traçabilité complète | `init_database.sql` |

---

### Risque R05 : Conservation Excessive des Données
| Aspect | Description |
|--------|-------------|
| **Description** | Les données sont conservées au-delà de la durée nécessaire |
| **Cause Racine** | Absence de politique de purge automatique |
| **Conséquences** | Non-conformité RGPD Art. 5(1)(e), risque accru de fuite |
| **Personnes Affectées** | Tous les sujets enregistrés |
| **Mesures de Mitigation** | Voir Section 3.3 + Preuves Techniques ci-dessous |

#### Preuves Techniques de Mitigation (R05)
| Mesure | Implémentation | Fichier |
|--------|---------------|---------|
| Politique de rétention | Purge après 30 jours | `docs/init_database.sql` |
| Registre des traitements | Durées documentées | Phase 4 (Student 4) |
| Minimisation | Vecteurs uniquement (pas d'images brutes) | `secure_storage.py` |








## 3.3 Synthèse des Mesures de Mitigation (AI Act Art. 9)

| Risque | Mesure de Mitigation | Statut | Preuve Technique |
|--------|---------------------|--------|------------------|
| R01 (Fuite) | Chiffrement AES-256-GCM | ✅ Implémenté | `crypto_manager.py` |
| R01 (Fuite) | Clés stockées séparément | ✅ Implémenté | `data/keys/master.key` |
| R01 (Fuite) | Exclusion Git des clés | ✅ Implémenté | `.gitignore` |
| R02 (Spoofing) | Seuil de matching strict | ✅ Implémenté | `matching.py` (threshold=0.75) |
| R02 (Spoofing) | Logs des tentatives | ✅ Partiel | `init_database.sql` |
| R03 (Biais) | Dataset diversifié | ✅ Implémenté | 5 sujets, 3 séquences |
| R03 (Biais) | Analyse FAR/FRR par groupe | ⏳ À faire | Phase 3.2 |
| R04 (Accès) | Authentification JWT | ⏳ À faire | Phase 3.1 (API) |
| R04 (Accès) | Rate limiting | ⏳ À faire | Phase 3.1 (API) |
| R05 (Rétention) | Politique de purge 30 jours | ✅ Documenté | `init_database.sql` |
| R05 (Rétention) | Minimisation des données | ✅ Implémenté | Vecteurs 256D uniquement |
| R06 (Logs) | Logs horodatés | ✅ Documenté | `init_database.sql` |
| R06 (Logs) | Logs signés (intégrité) | ⏳ À faire | Future amélioration |
| R07 (Précision) | Tests de robustesse | ⏳ À faire | Phase 3.2 |

### Légende des Statuts
| Statut | Signification |
|--------|--------------|
| ✅ Implémenté | Code fonctionnel et testé |
| ✅ Partiel | Implémentation partielle ou documentée |
| ⏳ À faire | Prévu dans les phases suivantes |
| 📝 Documenté | Politique définie, implémentation pending |










## 3.4 Risques Résiduels (Après Mitigation)

| ID | Risque | Niveau Initial | Mesures Appliquées | Niveau Résiduel | Acceptable ? |
|----|--------|----------------|-------------------|-----------------|--------------|
| R01 | Fuite de données | 🔴 Élevé | Chiffrement AES-256 + Clés hors code | 🟡 Faible | ✅ Oui |
| R02 | Usurpation identité | 🟠 Moyen | Seuil strict + Logs | 🟡 Faible | ✅ Oui |
| R03 | Biais algorithmique | 🟠 Moyen | Dataset diversifié + Analyse | 🟠 Moyen | ⚠️ Surveillance requise |
| R04 | Accès non autorisé | 🔴 Élevé | JWT + RBAC (à venir) | 🟠 Moyen | ⚠️ À finaliser Phase 3.1 |
| R05 | Conservation excessive | 🟡 Faible | Politique 30 jours | 🟢 Très Faible | ✅ Oui |
| R06 | Altération logs | 🟠 Moyen | Logs horodatés | 🟠 Moyen | ⚠️ Signature à ajouter |
| R07 | Identification erronée | 🟠 Moyen | Tests de robustesse | 🟠 Moyen | ⚠️ Surveillance requise |

### Conclusion sur les Risques Résiduels
> *"Après application des mesures de mitigation techniques (chiffrement, pseudonymisation, minimisation, logs), la majorité des risques critiques (R01, R05) sont réduits à un niveau acceptable. Les risques résiduels moyens (R03, R04, R07) font l'objet d'une surveillance continue et seront adressés dans les phases suivantes (Phase 3.1 API sécurisée, Phase 3.2 Analyse de biais). Le niveau de risque global est considéré comme **acceptable pour un prototype académique** (Section 9 - Academic Simplifications)."*

### Conditions d'Acceptabilité
| Condition | Statut |
|-----------|--------|
| Risques critiques (🔴) tous mitigés | ✅ Oui |
| Risques moyens (🟠) sous surveillance | ✅ Oui |
| Documentation complète fournie | ✅ Oui |
| Mesures techniques implémentées et testées | ✅ Oui (Phase 2.2 validée) |
| Plan d'amélioration pour risques résiduels | ✅ Oui (Phases 3.1 & 3.2) |








*********************************************************************************************
*********************************************************************************************
*********************************************************************************************
📁 Projet Gait Recognition
│
└── 🛡️ 3. MITIGATION DES RISQUES (DPIA Section 3)
    │
    ├── ✅ Chiffrement AES-256 (mitigation fuite)
    │   └── 📄 src/security/crypto_manager.py
    │       └── class AESCryptoManager
    │           └── Implémentation complète AES-GCM
    │
    ├── ✅ Clés stockées séparément des données
    │   └── 📄 data/keys/master.key
    │       └── Fichier externe → chargé dans SecureTemplateStorage
    │
    ├── ✅ Seuil de matching (réduction spoofing)
    │   └── 📄 src/models/matching.py
    │       └── threshold = 0.75 (configurable)
    │
    ├── ✅ Logs pour traçabilité des accès
    │   └── 📄 docs/init_database.sql
    │       └── CREATE TABLE access_logs
    │
    ├── ✅ Minimisation (réduction impact fuite)
    │   └── 📄 src/security/secure_storage.py
    │       └── Vecteurs 256D uniquement (pas d'images brutes)
    │
    ├── ✅ Politique de rétention 30 jours
    │   └── 📄 docs/init_database.sql
    │       └── -- Rétention: 30 jours max
    │
    └── ✅ Exclusion Git des clés
        └── 📄 .gitignore
            └── ligne: data/keys/


*********************************************************************************************
*********************************************************************************************
*********************************************************************************************






## 4.1 Conclusion Globale de Conformité

### Synthèse de l'Analyse
| Critère d'Évaluation | État | Justification |
|---------------------|------|--------------|
| **Base légale** (RGPD Art. 9) | ✅ Valide | Recherche scientifique + garanties appropriées |
| **Minimisation** (RGPD Art. 5) | ✅ Respecté | Vecteurs 256D uniquement, pas d'images brutes |
| **Sécurité** (RGPD Art. 32) | ✅ Implémenté | AES-256-GCM, clés hors code, .gitignore vérifié |
| **Transparence** (RGPD Art. 12) | ⚠️ Partiel | Notice utilisateur à finaliser (Phase 3.1) |
| **Classification AI Act** | ✅ High-Risk identifié | Annex III, point 1(b) - mesures Art. 9-15 appliquées |
| **Risques résiduels** | ✅ Acceptables | Tous les risques critiques mitigés, moyens sous surveillance |

### Verdict de Conformité
> *"Au terme de cette analyse d'impact, le traitement de données biométriques par reconnaissance de la démarche est considéré comme **CONFORME aux exigences du RGPD et de l'AI Act**, sous réserve du respect des conditions suivantes :*
>
> 1. *Maintien des mesures de chiffrement AES-256-GCM pour tous les templates stockés*
> 2. *Application stricte de la politique de rétention (purge après 30 jours)*
> 3. *Finalisation des mesures d'authentification JWT et de rate limiting (Phase 3.1)*
> 4. *Surveillance continue des biais algorithmiques (Phase 3.2)*
> 5. *Documentation complète des limites du prototype dans le rapport final*
>
> *Dans le contexte académique du projet (Section 9 - Academic Simplifications), ces conditions sont réalisables et le niveau de risque résiduel est acceptable."*

### Limites de l'Analyse (Transparence)
| Limite | Impact | Atténuation |
|--------|--------|-------------|
| Dataset réduit (5-10 personnes) | Biais potentiels non détectés | Analyse de biais prévue Phase 3.2 |
| Prototype local (pas de déploiement réel) | Risques opérationnels non testés | Architecture documentée pour production |
| DPIA simulée (contexte académique) | Validation juridique formelle manquante | Argumentation basée sur textes officiels + preuves techniques |
| Détection de vivacité non implémentée | Risque spoofing résiduel | Seuil de matching strict + logs de traçabilité |








## 4.2 Recommandations pour Mesures Complémentaires

### Recommandations Prioritaires (À implémenter avant déploiement réel)

| ID | Recommandation | Catégorie | Effort | Impact Conformité |
|----|---------------|-----------|--------|------------------|
| REC-01 | Implémenter détection de vivacité (liveness detection) | Sécurité AI Act Art. 15 | 🟡 Moyen | 🔴 Élevé |
| REC-02 | Ajouter signature cryptographique des logs | Traçabilité AI Act Art. 12 | 🟢 Faible | 🟠 Moyen |
| REC-03 | Interface de supervision humaine (mockup) | Oversight AI Act Art. 14 | 🟢 Faible | 🟠 Moyen |
| REC-04 | Chiffrement des communications (TLS 1.3 simulé) | Sécurité RGPD Art. 32 | 🟡 Moyen | 🔴 Élevé |
| REC-05 | Registre des traitements complet (Excel/PDF) | Gouvernance ISO 27701 | 🟢 Faible | 🟠 Moyen |

### Recommandations Secondaires (Améliorations continues)

| ID | Recommandation | Catégorie | Effort | Impact Conformité |
|----|---------------|-----------|--------|------------------|
| REC-06 | Analyse de biais par groupe démographique | Équité AI Act Art. 10 | 🟡 Moyen | 🟠 Moyen |
| REC-07 | Mécanisme de mise à jour des templates | Exactitude RGPD Art. 5(1)(d) | 🟠 Élevé | 🟡 Faible |
| REC-08 | Interface de consultation des données (Art. 15 RGPD) | Droits des personnes | 🟡 Moyen | 🟠 Moyen |
| REC-09 | Audit de sécurité externe (pentest simplifié) | Sécurité RGPD Art. 32 | 🟠 Élevé | 🟠 Moyen |
| REC-10 | Formation des utilisateurs à la protection des données | Gouvernance ISO 27701 | 🟢 Faible | 🟡 Faible |

### Priorisation des Recommandations









## 4.3 Processus de Validation de la DPIA

### Parties Prenantes à Consulter
| Rôle | Nom/Fonction | Contribution Attendue | Statut |
|------|-------------|----------------------|--------|
| Responsable de traitement | [À compléter : Nom du professeur responsable] | Validation finale de la conformité | ⏳ À désigner |
| DPO (simulé) | [À compléter : Étudiant Role 3 ou enseignant] | Revue technique des mesures de sécurité | ✅ Rôle assumé |
| Expert technique | Student 1 & 2 (AI + Security) | Vérification implémentation des mitigations | ✅ Validé |
| Représentant des personnes | [Simulé : Consentement des 5 sujets] | Validation du consentement et de l'information | ✅ Simulé |
| Autorité de contrôle | CNIL (France) / Instance nationale | Notification si required (non requis pour académique) | ℹ️ Information only |

### Processus de Validation (Workflow)








## 4.4 Plan de Révision et de Surveillance Continue

### Déclencheurs de Révision de la DPIA
| Événement Déclencheur | Action Requise | Délai |
|----------------------|---------------|-------|
| Modification de l'objectif du traitement | Réévaluation base légale + proportionnalité | Avant déploiement |
| Changement de dataset (nouvelles personnes) | Mise à jour analyse des risques + biais | Avant intégration |
| Mise à jour majeure de l'architecture | Revue mesures de sécurité + chiffrement | Avant déploiement |
| Incident de sécurité (fuite, accès non autorisé) | Analyse post-incident + mise à jour risques | Sous 72h + révision complète |
| Évolution réglementaire (nouveau guide CNIL, AI Act finalisé) | Mise en conformité avec nouvelles exigences | Sous 3 mois |
| Passage du prototype académique à un usage réel | DPIA complète avec validation DPO réel | Avant tout déploiement |

### Calendrier de Révision Planifié
| Date | Type de Révision | Périmètre | Responsable |
|------|-----------------|-----------|-------------|
| Fin de projet (Semaine 8) | Révision finale académique | Validation livrables | Student 3 + Professeur |
| +6 mois (si projet continue) | Révision technique | Mise à jour code + tests | Student 1+2 |
| +12 mois | Révision réglementaire | Alignement avec évolutions AI Act | Student 3 |
| Avant tout déploiement réel | DPIA formelle complète | Validation DPO + autorité | Responsable traitement |

### Surveillance Continue des Risques Résiduels
| Risque Résiduel | Indicateur de Surveillance | Fréquence | Seuil d'Alerte |
|----------------|---------------------------|-----------|----------------|
| R03 (Biais algorithmique) | Écart FAR/FRR entre groupes > 15% | À chaque ajout de sujet | Alert Student 1 |
| R04 (Accès non autorisé) | Tentatives échouées > 5/minute | Monitoring logs en temps réel | Alert Student 2 |
| R07 (Identification erronée) | Taux d'erreur global > 10% | Tests de validation hebdomadaires | Ré-entraînement modèle |

### Documentation des Mises à Jour
> *"Toute révision de la présente DPIA fera l'objet :*
> - *D'un numéro de version incrémenté (ex: v1.0 → v1.1)*
> - *D'un journal des modifications (changelog) dans `/docs/DPIA_Changelog.md`*
> - *D'une nouvelle validation par les parties prenantes concernées*
> - *D'un archivage de la version précédente avec mention 'OBSOLETE'"*







*********************************************************************************************
*********************************************************************************************
*********************************************************************************************
📁 Projet Gait Recognition
│
└── 📋 4. MAINTIEN DE LA CONFORMITÉ DANS LE TEMPS (DPIA Section 4)
    │
    ├── ✅ Chiffrement systématique (tous templates)
    │   └── 📄 src/security/crypto_manager.py
    │       └── def encrypt() → appelé dans save_template()
    │           └── AES-256-GCM appliqué systématiquement
    │
    ├── ⚠️ Politique de rétention 30 jours
    │   └── 📄 docs/init_database.sql
    │       ├── -- "Purge after 30 jours" (commentaire)
    │       └── 🔜 Future implémentation (purge automatique)
    │
    ├── ⏳ Authentification JWT (à finaliser)
    │   └── 📄 src/api/auth.py (prévu - Phase 3.1)
    │       └── Structure API FastAPI prévue
    │
    ├── ⏳ Surveillance des biais en continu
    │   └── 📄 src/utils/evaluate_bias.py (prévu - Phase 3.2)
    │       └── Métriques FAR/FRR calculées
    │
    ├── ✅ Logs horodatés pour traçabilité
    │   └── 📄 docs/init_database.sql
    │       └── CREATE TABLE access_logs (timestamp)
    │
    └── ✅ Archive des versions de la DPIA
        └── 📁 Repository Git
            └── Tag: v1.0-dpia-approved



*********************************************************************************************
*********************************************************************************************
*********************************************************************************************

