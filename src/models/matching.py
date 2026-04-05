# src/models/matching.py
"""
Module de matching (comparaison) pour la reconnaissance de démarche.
Compare un vecteur de requête avec la base de données de templates.
"""

import numpy as np
from pathlib import Path
from typing import Tuple, Optional, List


class GaitMatcher:
    """
    Compare des vecteurs biométriques pour l'identification.
    """

    def __init__(self, threshold: float = 0.85):
        """
        Args:
            threshold: Seuil de similarité pour l'identification.
                      Si similarité > threshold → Identifié
                      Si similarité < threshold → Non identifié
                      
                      Valeurs typiques : 0.75 à 0.95
                      Plus élevé = plus strict (moins de faux positifs)
                      Plus bas = plus permissif (moins de faux négatifs)
        """
        self.threshold = threshold

    def cosine_similarity(self, vector_a: np.ndarray, vector_b: np.ndarray) -> float:
        """
        Calcule la similarité cosinus entre deux vecteurs.
        
        Args:
            vector_a: Premier vecteur (256D)
            vector_b: Deuxième vecteur (256D)
            
        Returns:
            Similarité entre 0 et 1
        """
        # Produit scalaire
        dot_product = np.dot(vector_a, vector_b)
        
        # Normes des vecteurs
        norm_a = np.linalg.norm(vector_a)
        norm_b = np.linalg.norm(vector_b)
        
        # Éviter la division par zéro
        if norm_a == 0 or norm_b == 0:
            return 0.0
        
        # Similarité cosinus
        similarity = dot_product / (norm_a * norm_b)
        
        return float(similarity)

    def match(self, query_vector: np.ndarray, database_vectors: dict) -> Tuple[Optional[str], float]:
        """
        Compare un vecteur de requête avec tous les templates de la base.
        
        Args:
            query_vector: Le vecteur à identifier
            database_vectors: Dict {user_id: vector}
            
        Returns:
            (user_id, score) si trouvé, (None, score_max) sinon
        """
        best_match_id = None
        best_score = 0.0
        
        for user_id, template_vector in database_vectors.items():
            similarity = self.cosine_similarity(query_vector, template_vector)
            
            if similarity > best_score:
                best_score = similarity
                best_match_id = user_id
        
        # Vérifier si le score dépasse le seuil
        if best_score >= self.threshold:
            return best_match_id, best_score
        else:
            return None, best_score

    def evaluate(self, test_cases: List[Tuple[str, np.ndarray, str]]) -> dict:
        """
        Évalue les performances du système.
        
        Args:
            test_cases: Liste de (user_id, vector, expected_result)
                       expected_result = 'same' si même personne, 'different' sinon
            
        Returns:
            Dict avec FAR, FRR, accuracy
        """
        true_positives = 0
        false_positives = 0
        true_negatives = 0
        false_negatives = 0
        
        for user_id, vector, expected in test_cases:
            # Simuler une recherche dans la base (simplifié)
            # Dans un cas réel, on comparerait avec tous les autres utilisateurs
            pass  # À implémenter selon tes besoins
        
        # Métriques simplifiées pour l'instant
        return {
            "accuracy": "À calculer avec vrais tests",
            "threshold": self.threshold
        }


# 🔍 Script de test
if __name__ == "__main__":
    print("🧪 Test du module de matching...")
    print("=" * 60)
    
    # Créer des vecteurs de test
    # Vecteur 1 : personne A
    vector_a = np.random.rand(256).astype(np.float32)
    
    # Vecteur 2 : personne A (légèrement différent - même personne)
    vector_a_similar = vector_a + np.random.normal(0, 0.1, 256).astype(np.float32)
    vector_a_similar = np.clip(vector_a_similar, 0, 1)
    
    # Vecteur 3 : personne B (très différent)
    vector_b = np.random.rand(256).astype(np.float32)
    
    matcher = GaitMatcher(threshold=0.85)
    
    # Test 1 : Même personne
    similarity_same = matcher.cosine_similarity(vector_a, vector_a_similar)
    print(f"\n👤 Test 1 - Même personne (A vs A相似):")
    print(f"   Similarité : {similarity_same:.4f}")
    print(f"   Seuil : {matcher.threshold}")
    print(f"   Résultat : {'✅ IDENTIFIÉ' if similarity_same >= matcher.threshold else '❌ NON IDENTIFIÉ'}")
    
    # Test 2 : Personnes différentes
    similarity_diff = matcher.cosine_similarity(vector_a, vector_b)
    print(f"\n👥 Test 2 - Personnes différentes (A vs B):")
    print(f"   Similarité : {similarity_diff:.4f}")
    print(f"   Seuil : {matcher.threshold}")
    print(f"   Résultat : {'❌ FAUX POSITIF!' if similarity_diff >= matcher.threshold else '✅ REJET CORRECT'}")
    
    # Test 3 : Matching avec base de données
    print(f"\n🔍 Test 3 - Recherche dans la base:")
    database = {
        "Sujet_01": vector_a,
        "Sujet_02": vector_b
    }
    
    # Rechercher vector_a_similar (devrait trouver Sujet_01)
    matched_id, score = matcher.match(vector_a_similar, database)
    print(f"   Requête : vector_a_similar")
    print(f"   Résultat : {matched_id} (score: {score:.4f})")
    print(f"   Attendu : Sujet_01")
    print(f"   Status : {'✅ CORRECT' if matched_id == 'Sujet_01' else '❌ ÉCHEC'}")
    
    print("\n" + "=" * 60)
    print("✅ Test de matching terminé !")
    print("\n💡 Prochaine étape : Tester avec de VRAIS templates générés depuis tes vidéos !")