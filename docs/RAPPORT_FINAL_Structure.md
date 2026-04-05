# 📄 Rapport Final - Gait Recognition System
> Projet académique | Conforme RGPD, AI Act, ISO 27701  
> Aligné PopEye (Horizon Europe) | Version 1.0

---

## 1. INTRODUCTION (2-3 pages)
### 1.1 Contexte du projet
- [ ] Alignement avec PopEye / Horizon Europe
- [ ] Problématique : reconnaissance biométrique éthique
- [ ] Pourquoi la démarche vs reconnaissance faciale

### 1.2 Objectifs
- [ ] Technique : Pipeline fonctionnel (< 2s)
- [ ] Conformité : RGPD + AI Act + ISO
- [ ] Pédagogique : Apprentissage Privacy-by-Design

### 1.3 Périmètre et Limites
- [ ] Inclus : Dataset 5 personnes, CPU-only, prototype local
- [ ] Exclus : Déploiement réel, GPU, grande échelle
- [ ] Simplifications académiques (Section 9 PDF)

---

## 2. ARCHITECTURE TECHNIQUE (6-8 pages)
### 2.1 Conception d'ensemble
- [ ] Diagramme des couches (Acquisition → API)
- [ ] Flux de données : Vidéo → GEI → Vecteur → Matching

### 2.2 Choix technologiques (justifiés)
- [ ] OpenCV : Extraction silhouettes
- [ ] NumPy/TensorFlow : Vecteurs biométriques
- [ ] Cryptography : AES-256-GCM
- [ ] PostgreSQL (schéma) : Stockage sécurisé

### 2.3 Modèle AI (performances + biais)
- [ ] Architecture : Template Matching / CNN simple
- [ ] Métriques : Similarité cosinus, seuil 0.75
- [ ] Limites : Dataset réduit, analyse de biais à compléter

### 2.4 Implémentation sécurité
- [ ] Chiffrement : AES-256-GCM (preuve : `crypto_manager.py`)
- [ ] Clés : Stockage externe + .gitignore (preuve : `master.key`)
- [ ] Minimisation : Vecteurs 256D uniquement (preuve : `secure_storage.py`)

---

## 3. ANALYSE CONFORMITÉ (8-10 pages) ⭐ CLÉ
### 3.1 DPIA Complète ✅ DÉJÀ RÉDIGÉE
- [ ] Copier `/docs/DPIA_Report.md` ici
- [ ] Ajouter matrice de traçabilité DPIA ↔ Code

### 3.2 Classification AI Act
- [ ] High-Risk (Annex III, point 1(b))
- [ ] Exigences Art. 9-15 appliquées/simulées

### 3.3 Mapping ISO 29100
- [ ] Tableau 6 principes ↔ implémentation technique

### 3.4 Gouvernance ISO 27701
- [ ] Registre des traitements (template Excel)
- [ ] Matrice RACI (4 rôles étudiants)
- [ ] Politique de rétention (30 jours)

---

## 4. DISCUSSION (4-5 pages)
### 4.1 Limites du prototype
- [ ] Dataset réduit (5 personnes)
- [ ] Pas de détection de vivacité
- [ ] Performance : 2.31s vs objectif <2s

### 4.2 Améliorations possibles
- [ ] Détection de vivacité (anti-spoofing)
- [ ] API sécurisée JWT + TLS
- [ ] Analyse de biais par groupe démographique

### 4.3 Enseignements tirés
- [ ] Privacy-by-Design : plus facile en amont
- [ ] Conformité : nécessite preuves techniques
- [ ] Architecture modulaire : facilite la maintenance

---

## 5. CONCLUSION (1-2 pages)
- [ ] Synthèse : Objectifs atteints ?
- [ ] Valeur ajoutée : Prototype conforme + fonctionnel
- [ ] Perspectives : Vers un déploiement réel ?

---

## ANNEXES
- [ ] Extraits de code commentés
- [ ] Screenshots du système
- [ ] Logs de test
- [ ] Registre des traitements (Excel)
- [ ] Matrice de traçabilité complète