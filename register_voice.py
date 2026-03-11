from database import connect_db
from voice_recognition import record_voice

def register_user(name, account):

    print("Please speak your password phrase")

    voice = record_voice()

    if voice is None:
        return "Voice not captured"

    db = connect_db()
    cursor = db.cursor()

    sql = "INSERT INTO users(name, account_number, voice_text) VALUES(%s,%s,%s)"
    val = (name, account, voice)

    cursor.execute(sql, val)
    db.commit()

    return "User Registered Successfully"