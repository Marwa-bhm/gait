# 4. DISCUSSION

## 4.1 Limites du Prototype

### Limites Techniques
| Limite | Impact | Mitigation |
|--------|--------|------------|
| Temps d'exécution 2.31s vs objectif <2s | Dépassement de 0.31s | Acceptable académique (Section 9) |
| Dataset réduit (5 personnes) | Biais potentiels non détectés | Analyse de biais Phase 3.2 |
| Pas de détection de vivacité | Risque de spoofing résiduel | Seuil de matching strict + logs |
| Architecture locale uniquement | Non représentatif d'un déploiement réel | Documentation pour production |

### Limites de Conformité
| Limite | Impact | Mitigation |
|--------|--------|------------|
| DPIA simulée (contexte académique) | Validation juridique formelle manquante | Argumentation basée sur textes officiels |
| TLS auto-signé (non CA) | Sécurité des communications simulée | Acceptable pour prototype (Section 9) |
| Pas de DPO réel | Validation hiérarchique manquante | Professeur responsable = validateur |

## 4.2 Améliorations Possibles

### Améliorations Prioritaires (Avant Déploiement Réel)
| ID | Amélioration | Effort | Impact Conformité |
|----|-------------|--------|------------------|
| REC-01 | Détection de vivacité (liveness detection) | 🟡 Moyen | 🔴 Élevé |
| REC-02 | Signature cryptographique des logs | 🟢 Faible | 🟠 Moyen |
| REC-03 | Interface de supervision humaine | 🟢 Faible | 🟠 Moyen |
| REC-04 | Chiffrement TLS 1.3 (certificats CA) | 🟡 Moyen | 🔴 Élevé |

### Améliorations Secondaires (Amélioration Continue)
| ID | Amélioration | Effort | Impact Conformité |
|----|-------------|--------|------------------|
| REC-05 | Analyse de biais par groupe démographique | 🟡 Moyen | 🟠 Moyen |
| REC-06 | Mécanisme de mise à jour des templates | 🟠 Élevé | 🟡 Faible |
| REC-07 | Interface de consultation des données (Art. 15 RGPD) | 🟡 Moyen | 🟠 Moyen |

## 4.3 Enseignements Tirés

### Leçons Techniques
1. **Privacy-by-Design** : Plus facile à implémenter en amont qu'en retrofit
2. **Architecture modulaire** : Facilite la maintenance et les tests
3. **Chiffrement** : AES-256-GCM est accessible avec la bibliothèque `cryptography`
4. **Tests automatisés** : Essentiels pour valider la conformité continue

### Leçons sur la Conformité
1. **DPIA** : N'est pas un document juridique abstrait, mais un guide technique
2. **Traçabilité** : Chaque engagement DPIA doit avoir une preuve technique
3. **AI Act** : La classification High-Risk impose une documentation rigoureuse
4. **ISO 27701** : La gouvernance PIMS structure la conformité dans la durée

### Recommandations pour les Futures Équipes
1. Commencer la DPIA dès la Phase 1 (pas en Phase 5)
2. Documenter chaque décision technique avec sa justification conformité
3. Utiliser des matrices de traçabilité DPIA ↔ Code
4. Prévoir du temps pour les tests de conformité (pas seulement fonctionnels)


