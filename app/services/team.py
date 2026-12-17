from app.models import Team
from sqlalchemy.orm import Session

def get_by_id(db: Session, id: int) -> Team | None:
    return db.query.filter(Team.id == id).first()

def create(db: Session, data: dict) -> Team:
    team = Team(**data)
    db.add(team)
    try:
        db.commit()
        db.refresh(team)
    except Exception:
        db.rollback()
        raise

    return team
