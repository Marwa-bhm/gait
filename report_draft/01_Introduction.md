# 1. Introduction
## 1.1 Contexte
Projet aligné avec PopEye (Horizon Europe)...
## 1.2 Objectifs
- Technique : Pipeline fonctionnel
- Conformité : RGPD + AI Act + ISO

*******************************************************************
# 1. INTRODUCTION

## 1.1 Contexte du Projet (PopEye / Horizon Europe)

Ce projet s'inscrit dans le cadre des initiatives européennes de recherche, notamment le projet **PopEye (Horizon Europe)**, qui vise à développer des technologies de sécurité respectueuses des valeurs fondamentales européennes.

**Problématique actuelle :**
La reconnaissance faciale soulève d'importantes préoccupations éthiques et de confidentialité (collecte de traits du visage, surveillance de masse, biais algorithmiques).

**Solution proposée :**
La **reconnaissance biométrique par la démarche (Gait Recognition)** représente une alternative convaincante car :
- **Distance** : Identification possible sans coopération directe du sujet
- **Moins intrusif** : Silhouette suffisante, pas de traits faciaux haute résolution
- **Souveraineté européenne** : Alternative éthique aux systèmes déployés ailleurs dans le monde

## 1.2 Objectifs du Projet

| Objectif | Description | Statut |
|----------|-------------|--------|
| Technique | Pipeline fonctionnel (< 2.5s par identification) | ✅ Atteint (2.31s) |
| Conformité | RGPD + AI Act + ISO 27701 | ✅ DPIA complète |
| Sécurité | Chiffrement AES-256 des templates | ✅ Implémenté |
| Pédagogique | Apprentissage Privacy-by-Design | ✅ En cours |

## 1.3 Périmètre et Limites

### Inclus (Scope)
- ✅ Dataset : 5 personnes minimum (mini-dataset maison)
- ✅ Traitement : CPU uniquement (pas de GPU requis)
- ✅ Architecture : 100% locale (pas de cloud)
- ✅ Conformité : DPIA simulée mais bien argumentée

### Exclus (Hors Scope)
- ❌ Déploiement en conditions réelles opérationnelles
- ❌ Équipements spécialisés (caméras haute performance)
- ❌ Base de données à grande échelle (>10 personnes)
- ❌ Algorithmes deep learning hautement optimisés

### Simplifications Académiques (Section 9 PDF)
Conformément aux simplifications acceptées dans ce contexte académique :
- Utilisation d'un dataset réduit (5 personnes)
- Simulation de la capture vidéo via lecture de fichiers
- Template matching si deep learning trop complexe
- Certificats auto-signés pour TLS
- DPIA complète mais simulée (bien argumentée)
- Infrastructure 100% locale (cloud non requis)
- **Priorité à la démonstration plutôt qu'à l'optimisation**