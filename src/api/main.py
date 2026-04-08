# src/api/main.py
"""
API FastAPI pour le système de reconnaissance de démarche.
Conforme Section 4.2 et 4.3 du cahier des charges.
"""

from fastapi import FastAPI, HTTPException, Depends, status
from fastapi.security import OAuth2PasswordRequestForm, OAuth2PasswordBearer
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from jose import JWTError, jwt
from datetime import datetime, timedelta
from typing import Optional
import time

from src.api.schemas import EnrollRequest, IdentifyRequest, IdentifyResponse, HealthResponse
from src.api.auth import create_access_token, get_current_user, ACCESS_TOKEN_EXPIRE_MINUTES
from src.api.logger import log_event
from src.preprocessing.gait_preprocessor import GaitPreprocessor
from src.models.feature_extractor import FeatureExtractor
from src.models.matching import GaitMatcher
from src.security.secure_storage import SecureTemplateStorage

app = FastAPI(title="Gait Recognition API", version="1.0")

storage = SecureTemplateStorage()
matcher = GaitMatcher(threshold=0.75)
preprocessor = GaitPreprocessor(skip_frames=4)
extractor = FeatureExtractor()

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/token")

@app.get("/", response_class=HTMLResponse)
async def root():
    return """
    <html>
        <head><title>Gait Recognition API</title></head>
        <body>
            <h1>🚶 Gait Recognition API</h1>
            <p>API fonctionnelle - Prototype académique</p>
            <ul>
                <li><a href="/docs">📚 Documentation Interactive (Swagger UI)</a></li>
                <li><a href="/redoc">📖 Documentation Alternative (ReDoc)</a></li>
                <li><a href="/health">💚 Health Check</a></li>
            </ul>
        </body>
    </html>
    """


@app.get("/test")
async def simple_test_page():
    """Page de test simplifiée"""
    return FileResponse("src/api/simple_ui.html")


@app.get("/health", response_model=HealthResponse)
async def health_check():
    return {"status": "ok", "version": "1.0"}

@app.post("/token")
async def login(form_data: OAuth2PasswordRequestForm = Depends()):
    if form_data.username == "demo" and form_data.password == "demo123":
        access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
        access_token = create_access_token(
            data={"sub": form_data.username},
            expires_delta=access_token_expires
        )
        return {"access_token": access_token, "token_type": "bearer"}
    
    raise HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Identifiants invalides",
        headers={"WWW-Authenticate": "Bearer"},
    )

@app.post("/identify", response_model=IdentifyResponse)
async def identify(
    request: IdentifyRequest, 
    current_user: dict = Depends(get_current_user)
):
    start_time = time.time()
    
    try:
        sils = preprocessor.extract_silhouettes(request.video_path)
        gei = preprocessor.create_gei(sils)
        gei_norm = preprocessor.normalize_gei(gei)
        
        query_vector = extractor.extract(gei_norm)
        
        database = {}
        for uid in storage.list_templates():
            database[uid] = storage.load_template(uid)
            
        matched_id, score = matcher.match(query_vector, database)
        
        elapsed = time.time() - start_time
        
        log_event(
            event_type="IDENTIFY",
            user_id=current_user["username"],
            action=f"Identification attempt - Score: {score:.4f}",
            details={
                "video_path": request.video_path, 
                "time_sec": round(elapsed, 2),
                "matched": matched_id
            },
            success=(matched_id is not None)
        )
        
        return IdentifyResponse(
            identified=(matched_id is not None),
            user_id=matched_id,
            score=round(score, 4),
            time_sec=round(elapsed, 2)
        )
        
    except FileNotFoundError as e:
        log_event(
            event_type="ERROR",
            user_id=current_user["username"],
            action=f"Video not found: {request.video_path}",
            success=False
        )
        raise HTTPException(status_code=404, detail=f"Vidéo introuvable: {e}")
        
    except Exception as e:
        log_event(
            event_type="ERROR",
            user_id=current_user["username"],
            action=f"Identification error: {str(e)}",
            success=False
        )
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/enroll", response_model=dict)
async def enroll(
    request: EnrollRequest,
    current_user: dict = Depends(get_current_user)
):
    try:
        sils = preprocessor.extract_silhouettes(request.video_path)
        gei = preprocessor.create_gei(sils)
        gei_norm = preprocessor.normalize_gei(gei)
        
        vector = extractor.extract(gei_norm)
        
        storage.save_template(user_id=request.user_id, vector=vector)
        
        log_event(
            event_type="ENROLL",
            user_id=current_user["username"],
            action=f"New template enrolled: {request.user_id}",
            details={"video_path": request.video_path},
            success=True
        )
        
        return {"status": "enrolled", "user_id": request.user_id}
        
    except Exception as e:
        log_event(
            event_type="ERROR",
            user_id=current_user["username"],
            action=f"Enrollment error: {str(e)}",
            success=False
        )
        raise HTTPException(status_code=500, detail=str(e))
    
    
    
