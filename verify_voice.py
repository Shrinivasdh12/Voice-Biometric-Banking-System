from database import connect_db
from voice_recognition import record_voice

def verify_user(account):

    print("Speak your voice password")

    voice = record_voice()

    db = connect_db()
    cursor = db.cursor()

    sql = "SELECT voice_text FROM users WHERE account_number=%s"
    cursor.execute(sql,(account,))
    result = cursor.fetchone()

    if result:

        stored_voice = result[0]

        if stored_voice.lower() == voice.lower():
            return "Authentication Successful"
        else:
            return "Voice Not Matched"

    return "Account Not Found"