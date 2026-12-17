from app.models import ApiKey
import hashlib
import secrets
from sqlalchemy.orm import Session

def get_by_id(db: Session, id: int) -> ApiKey | None:
    return db.query.filter(ApiKey.id == id).first()

def create(db: Session, data: dict) -> ApiKey:
    apiKey = ApiKey(**data)
    db.add(apiKey)
    try:
        db.commit()
        db.refresh(apiKey)
    except Exception:
        db.rollback()
        raise

    return apiKey

def generate_api_key() -> tuple[str, str, str]:
    raw = secrets.token_hex(32)
    hashed = hashlib.sha256(raw.encode()).hexdigest()
    prefix = raw[:8]  # e.g. "sk-abc12"
    return raw, hashed, prefix
