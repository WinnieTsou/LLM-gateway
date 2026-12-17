from app.db import SessionLocal
from app.services import api_key
from app.services import team

def main():
    print("========== Create Team ==========")
    name = input("Team name: ").strip()
    if not name:
        print("Name cannot be empty")
        return

    monthly_token_budget = input("Monthly token budget: ").strip()
    if not monthly_token_budget:
        print("Monthly token budget cannot be empty")
        return

    raw, hashed, prefix = api_key.generate_api_key()

    db = SessionLocal()
    try:
        new_team = team.create(db, {"name": name, "monthly_token_budget": monthly_token_budget})
        new_api_key = api_key.create(db, {
            "team_id": new_team.id,
            "hash_key": hashed,
            "key_prefix": prefix,
            "is_active": 1,
        })
        print(f"created team: {new_team.id}, token: {raw}")
    finally:
        db.close()

    print("Success!")

if __name__ == "__main__":
    main()
