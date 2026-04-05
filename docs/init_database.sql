-- docs/init_database.sql
-- Schéma de base de données sécurisé pour Gait Recognition
-- Conforme Section 4.3 : Séparation identité civile / données biométriques

-- 1. Extension pour le chiffrement (si nécessaire)
CREATE EXTENSION IF NOT EXISTS pgcrypto;

-- 2. Table des utilisateurs (Identités civiles pseudonymisées)
CREATE TABLE users (
    user_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    pseudonym VARCHAR(50) UNIQUE NOT NULL,  -- Ex: "Sujet_01"
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    is_active BOOLEAN DEFAULT TRUE
);

-- 3. Table des templates biométriques (DONNÉES SENSIBLES)
-- Séparée de la table users pour la sécurité (Art. 9 RGPD)
CREATE TABLE biometric_templates (
    template_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID NOT NULL REFERENCES users(user_id) ON DELETE CASCADE,
    encrypted_vector BYTEA NOT NULL,  -- Vecteur chiffré AES-256
    iv BYTEA NOT NULL,                -- Vecteur d'initialisation
    tag BYTEA NOT NULL,               -- Tag d'authentification GCM
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    CONSTRAINT fk_user FOREIGN KEY (user_id) REFERENCES users(user_id)
);

-- 4. Table des logs d'authentification (Traçabilité AI Act Art. 12)
CREATE TABLE access_logs (
    log_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID REFERENCES users(user_id),
    action VARCHAR(50) NOT NULL,  -- Ex: "ENROLL", "IDENTIFY", "FAILED"
    timestamp TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    ip_address INET,
    success BOOLEAN DEFAULT FALSE
);

-- 5. Index pour performance
CREATE INDEX idx_templates_user ON biometric_templates(user_id);
CREATE INDEX idx_logs_timestamp ON access_logs(timestamp);

-- 6. Politique de rétention (Purge automatique après 30 jours - Exemple)
-- Note: À implémenter via un job planifié (pg_cron) en production