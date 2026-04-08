📁 Étudiant 1 : AI & Modeling
│
└── 📋 1. PRÉPARATION DES DONNÉES
    │
    ├── ✅ Mini-dataset maison (5 sujets, 3 séquences chacun)
    │   └── 📄 data/raw/Sujet_01/, data/raw/Sujet_02/, ...
    │       └── data/metadata.csv
    │
    └── ✅ Statut : Terminé

└── 📋 2. EXTRACTION DE CARACTÉRISTIQUES
    │
    ├── ✅ GEI → Vecteur 256D (16×16 flatten + normalisation)
    │   └── 📄 src/preprocessing/gait_preprocessor.py
    │       └── src/models/feature_extractor.py
    │
    └── ✅ Statut : Terminé

└── 📋 3. ALGORITHME DE CORRESPONDANCE
    │
    ├── ✅ Similarité cosinus avec seuil 0,75
    │   └── 📄 src/models/matching.py
    │       └── GaitMatcher.cosine_similarity()
    │
    └── ✅ Statut : Terminé

└── 📋 4. ÉVALUATION DES PERFORMANCES
    │
    ├── ✅ Score : 99,7-99,94%
    ├── ✅ Temps : ~3 secondes
    ├── ✅ Seuil : 0,75
    │   └── 📄 src/utils/pipeline_integration_test.py
    │       └── src/api/main.py (endpoint /identify)
    │
    └── ✅ Statut : Terminé

└── 📋 5. ANALYSE DES BIAIS POTENTIELS
    │
    ├── ✅ 5 types documentés (genre, angle, vêtements, âge, éclairage)
    │   └── 📄 report_draft/02_Architecture_Technique.md
    │       └── Section 2.3.2
    │   └── 📄 docs/DPIA_Report.md
    │       └── Section 3.1.3
    │
    └── ✅ Statut : Terminé






🔐 Étudiant 2 : Security & Architecture
│
└── 📋 1. ARCHITECTURE TECHNIQUE GLOBALE
    │
    ├── ✅ Architecture en 5 couches (Acquisition → Prétraitement → Extraction → Stockage → API)
    │   └── 📄 report_draft/02_Architecture_Technique.md
    │       └── Section 2.1
    │   └── 📄 docs/init_database.sql
    │
    └── ✅ Statut : Terminé

└── 📋 2. CHIFFREMENT DES DONNÉES AU REPOS (AES-256)
    │
    ├── ✅ AES-256-GCM avec IV unique + tag d'authentification
    │   └── 📄 src/security/crypto_manager.py
    │       └── src/security/secure_storage.py
    │
    └── ✅ Statut : Terminé

└── 📋 3. COMMUNICATIONS SÉCURISÉES (TLS)
    │
    ├── ⚠️ Certificats auto-signés (simulé pour contexte académique - Section 9 PDF)
    │   └── 📄 report_draft/02_Architecture_Technique.md
    │       └── Section 2.4
    │   └── 📄 .gitignore (exclusion clés)
    │
    └── ⚠️ Statut : Simulé

└── 📋 4. GESTION DES DROITS D'ACCÈS (RBAC simplifié)
    │
    ├── ✅ Authentification JWT avec expiration (15 min)
    │   └── 📄 src/api/auth.py
    │       └── src/api/main.py (Depends get_current_user)
    │
    └── ✅ Statut : Terminé

└── 📋 5. JOURNALISATION ET TRACABILITÉ
    │
    ├── ✅ Logs structurés JSONL conformes AI Act Art. 12
    │   └── 📄 src/api/logger.py
    │       └── logs/api_access.jsonl
    │
    └── ✅ Statut : Terminé






⚖️ Étudiant 3 : GDPR & AI Act Compliance
│
└── 📋 1. DPIA COMPLÈTE
    │
    ├── ✅ 4 sections complètes (Description, Nécessité, Risques, Conclusion)
    │   └── 📄 docs/DPIA_Report.md
    │       └── report_draft/03_Compliance.md
    │
    └── ✅ Statut : Terminé

└── 📋 2. CLASSIFICATION AI ACT
    │
    ├── ✅ High-Risk AI System (Annex III, point 1(b) - biométrique)
    │   └── 📄 report_draft/03_Compliance.md
    │       └── Section 3.2
    │   └── 📄 Matrice AI Act Art. 9-15
    │
    └── ✅ Statut : Terminé

└── 📋 3. FONDEMENT JURIDIQUE
    │
    ├── ✅ RGPD Art. 9(2)(j) - Recherche scientifique avec garanties
    │   └── 📄 docs/DPIA_Report.md
    │       └── Section 1.3
    │   └── 📄 report_draft/03_Compliance.md
    │
    └── ✅ Statut : Terminé

└── 📋 4. ANALYSE DE PROPORTIONNALITÉ
    │
    ├── ✅ Balance bénéfices/risques documentée + 3 questions RGPD
    │   └── 📄 docs/DPIA_Report.md
    │       └── Section 2.3
    │   └── 📄 Matrice de traçabilité
    │
    └── ✅ Statut : Terminé

└── 📋 5. MESURES CORRECTIVES
    │
    ├── ✅ 10 recommandations priorisées (REC-01 à REC-10)
    │   └── 📄 docs/DPIA_Report.md
    │       └── Section 4.2
    │   └── 📄 report_draft/04_Discussion.md
    │
    └── ✅ Statut : Terminé








