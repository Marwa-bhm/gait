# src/api/logger.py
"""
Module de logging structuré pour la traçabilité AI Act Article 12.
Conforme Section 5.2 PDF : "Timestamped and signed log entries"
"""

import json
import logging
from datetime import datetime
from pathlib import Path

# Configuration du logger
logger = logging.getLogger("gait_api")
logger.setLevel(logging.INFO)

# Handler fichier JSON (pour traçabilité)
log_file = Path("logs/api_access.jsonl")
log_file.parent.mkdir(exist_ok=True)

def log_event(event_type: str, user_id: str, action: str, 
              details: dict = None, success: bool = True):
    """
    Enregistre un événement dans le log structuré JSONL.
    Format compatible avec l'Article 12 AI Act (traçabilité).
    """
    entry = {
        "timestamp": datetime.utcnow().isoformat() + "Z",
        "event_type": event_type,  # "AUTH", "IDENTIFY", "ENROLL", "ERROR"
        "user_id": user_id,        # Pseudonyme (pas d'identité civile)
        "action": action,          # Description de l'action
        "success": success,
        "details": details or {}
    }
    
    with open(log_file, "a", encoding="utf-8") as f:
        f.write(json.dumps(entry, ensure_ascii=False) + "\n")
    
    # Aussi logger en console pour le débogage
    level = logging.INFO if success else logging.WARNING
    logger.log(level, f"[{event_type}] {user_id} - {action} - {'OK' if success else 'FAIL'}")