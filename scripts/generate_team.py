from app.db import SessionLocal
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

    db = SessionLocal()
    try:
        new_team = team.create(db, {"name": name, "monthly_token_budget": monthly_token_budget})
        print(f"created team: {new_team.id}")
    finally:
        db.close()

    print("Success!")

if __name__ == "__main__":
    main()
