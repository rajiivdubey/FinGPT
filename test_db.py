from app.database import db

try:
    conn = db.get_db()
    print("Connected with database")
except Exception as e:
    print(e)
