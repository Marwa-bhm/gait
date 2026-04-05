Plan de Tests - Gait Recognition System

******************************************
Phase 1.1 - Environnement de Développement
******************************************

# 1. Vérifier que l'environnement virtuel est activé
# → Doit afficher (venv) au début du prompt

# 2. Vérifier la version Python
python --version
# Attendu : Python 3.8 ou supérieur

# 3. Vérifier les bibliothèques critiques
python -c "import cv2; print('✅ OpenCV:', cv2.__version__)"
python -c "import numpy; print('✅ NumPy:', numpy.__version__)"
python -c "import tensorflow; print('✅ TensorFlow:', tensorflow.__version__)"
python -c "from cryptography.hazmat.primitives.ciphers.aead import AESGCM; print('✅ Cryptography: OK')"
python -c "import fastapi; print('✅ FastAPI:', fastapi.__version__)"

# 4. Vérifier Git
git status
# Attendu : "On branch main" ou "No commits yet"

# 5. Vérifier la structure de dossiers
tree /F /A
# Attendu : /src, /data, /tests, /docs, /venv



**********************************************
Phase 1.2 - Dataset & Métadonnées
**********************************************

# 1. Vérifier la structure des dossiers
tree data /F
# Attendu : /data/raw, /data/processed, /data/templates

# 2. Vérifier la présence des vidéos (minimum 5 sujets)
dir data\raw /S /B | findstr ".mp4"
# Attendu : Au moins 5 fichiers .mp4

# 3. Générer les métadonnées
python src\utils\generate_metadata.py
# Attendu : "✅ metadata.csv généré avec X entrées"

# 4. Vérifier le fichier metadata.csv
type data\metadata.csv
# Attendu : En-têtes + au moins 5 lignes

# 5. Tester la lisibilité OpenCV
python src\utils\test_video_opencv.py
# Attendu : "🎉 Parfait ! Toutes les vidéos sont compatibles OpenCV"






***********************************************************
Phase 2.1.1 - Prétraitement Vidéo
***********************************************************

# 1. Lancer le préprocesseur
python src\preprocessing\gait_preprocessor.py

# 2. Vérifier le temps d'exécution
# Attendu : < 2.5s (acceptable académique)

# 3. Vérifier les images générées
dir data\processed\*.png
# Attendu : test_silhouette.png, test_gei.png

# 4. Vérifier les dimensions GEI
python -c "import cv2; img = cv2.imread('data/processed/test_gei.png'); print('Dimensions:', img.shape)"
# Attendu : (64, 64) ou similaire




*********************************************************
Phase 2.1.2 - Extraction de Caractéristiques
*********************************************************

# 1. Lancer l'extracteur
python src\models\feature_extractor.py

# 2. Vérifier le vecteur généré
# Attendu : "📏 Taille du vecteur : (256,)"

# 3. Vérifier le fichier template
dir data\templates\*.npy
# Attendu : Sujet_Test_01_template.npy

# 4. Vérifier le contenu du vecteur
python -c "import numpy as np; v = np.load('data/templates/Sujet_Test_01_template.npy'); print('Shape:', v.shape, '| Min:', v.min(), '| Max:', v.max())"
# Attendu : Shape (256,), valeurs entre 0 et 1




*******************************************************
Phase 2.1.3 - Matching & Identification
*******************************************************

# 1. Lancer le module de matching
python src\models\matching.py

# 2. Vérifier les scores de similarité
# Attendu : 
#   - Même personne : > 0.85
#   - Personnes différentes : < 0.85

# 3. Vérifier l'identification
# Attendu : "Status : ✅ CORRECT"



***********************************************
Phase 2.1.4 - Pipeline Intégré
***********************************************

# 1. Lancer le pipeline d'intégration
python src\utils\pipeline_integration_test.py

# 2. Vérifier le résultat final
# Attendu :
#   - "🆔 Identité trouvée : Sujet_01"
#   - "🎯 Score de similarité : 0.XXXX"
#   - "⏱️ Temps total pipeline : X.XXs"

# 3. Vérifier la contrainte de temps
# Attendu : < 2.5s (acceptable académique)



***********************************************
Phase 2.2.2 - Chiffrement AES-256
***********************************************


# 1. Lancer le module de chiffrement
python src\security\crypto_manager.py

# 2. Vérifier la génération de clé
# Attendu : "✅ Clé générée : 32 bytes (256 bits)"

# 3. Vérifier le chiffrement
# Attendu : ciphertext, iv, tag en base64

# 4. Vérifier le déchiffrement
# Attendu : "✅ DONNÉES RESTAURÉES À L'IDENTIQUE !"

# 5. Vérifier la détection d'altération
# Attendu : "✅ ALTÉRATION DÉTECTÉE : InvalidTag"




***********************************************
Phase 2.2.3 - Stockage Sécurisé
***********************************************

# 1. Lancer le module de stockage sécurisé
python src\security\secure_storage.py

# 2. Vérifier la création de la clé maître
dir data\keys\master.key
# Attendu : Fichier créé

# 3. Vérifier le template chiffré
dir data\templates\*_encrypted.json
# Attendu : Sujet_Test_01_encrypted.json

# 4. Vérifier le contenu chiffré (doit être illisible)
type data\templates\Sujet_Test_01_encrypted.json
# Attendu : Texte base64, pas de vecteurs lisibles

# 5. Vérifier la restauration
# Attendu : "✅ VECTEUR RESTAURÉ À L'IDENTIQUE !"



***********************************************
Tests de Sécurité & Conformité
***********************************************

# 1. Vérifier que la clé n'est PAS dans Git
git ls-files | findstr "master.key"
# Attendu : Aucun résultat (fichier ignoré)

# 2. Vérifier le .gitignore
type .gitignore
# Attendu : data/keys/, *.key présents

# 3. Vérifier le schéma de base de données
type docs\init_database.sql
# Attendu : Tables users, biometric_templates, access_logs

# 4. Vérifier la séparation des données (SQL)
# Attendu : users et biometric_templates sont des tables séparées

# 5. Vérifier les logs de test
dir data\processed\*.png
# Attendu : Images de test pour traçabilité




