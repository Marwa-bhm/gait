# 🛡️ Data Protection Impact Assessment (DPIA)
# Projet : Gait Recognition System (PopEye Alignment)

## 1. Description du Traitement (RGPD Art. 35.7)
### 1.1 Finalités
- Identification biométrique par la démarche à des fins de recherche académique.
- Alignement avec le projet européen PopEye (souveraineté technologique).

### 1.2 Données Concernées
- Données biométriques : Vecteurs de démarche (128D/256D), Silhouettes.
- Données exclus : Visages, noms réels (pseudonymisation appliquée).

### 1.3 Base Légale (RGPD Art. 9)
- Art. 9(2)(j) : Recherche scientifique (avec garanties appropriées).
- Consentement explicite simulé pour le mini-dataset maison.

## 2. Analyse de Nécessité et Proportionnalité
### 2.1 Nécessité
- Pourquoi la biométrie ? Alternative moins intrusive que la reconnaissance faciale.
- Pourquoi la démarche ? Identification à distance, respect de la vie privée.

### 2.2 Proportionnalité
- Minimisation : Stockage de vecteurs uniquement (pas d'images brutes).
- Limitation : Dataset restreint (5-10 personnes), usage local uniquement.

## 3. Évaluation des Risques (RGPD Art. 35.1)
| Risque | Probabilité | Impact | Niveau | Mesures de Mitigation |
|--------|-------------|--------|--------|----------------------|
| Fuite de données | Faible | Critique | Élevé | Chiffrement AES-256 (Implémenté Phase 2.2) |
| Usurpation d'identité | Moyenne | Élevé | Moyen | Seuil de matching strict, détection de vivacité (futur) |
| Biais algorithmique | Moyenne | Moyen | Moyen | Analyse de biais (Phase 3.2), dataset diversifié |
| Accès non autorisé | Moyenne | Critique | Élevé | Authentification JWT, RBAC (Phase 3.1) |

## 4. Mesures de Sécurité (RGPD Art. 32)
- Chiffrement au repos : AES-256-GCM (Validé Phase 2.2.3).
- Chiffrement en transit : TLS 1.3 (Simulé Phase 3.1).
- Pseudonymisation : Identifiants techniques (Sujet_01) vs identité civile.
- Rétention : Purge automatique après 30 jours (Schéma SQL Phase 2.2.3).

## 5. Conclusion de la DPIA
Le traitement présente des risques résiduels acceptables grâce aux mesures Privacy-by-Design implémentées (chiffrement, minimisation, séparation des données).