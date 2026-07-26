import sqlite3
import os


DB_NAME = "crypto_bot.db"


print(
    "🔥 DATABASE LOADED:",
    os.path.abspath(DB_NAME)
)



# =========================
# DATABASE CONNECTION
# =========================

def get_connection():

    conn = sqlite3.connect(
        DB_NAME,
        timeout=30
    )

    conn.execute(
        "PRAGMA journal_mode=WAL;"
    )

    conn.execute(
        "PRAGMA busy_timeout=30000;"
    )

    return conn





# =========================
# INIT DATABASE
# =========================

def init_db():

    conn = get_connection()
    cursor = conn.cursor()


    cursor.execute("""
    CREATE TABLE IF NOT EXISTS users(

        user_id INTEGER PRIMARY KEY,

        language TEXT DEFAULT 'en'

    )
    """)


    cursor.execute("""
    CREATE TABLE IF NOT EXISTS favorites(

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        user_id INTEGER,

        coin TEXT,

        UNIQUE(user_id, coin)

    )
    """)


    cursor.execute("""
    CREATE TABLE IF NOT EXISTS settings(

        user_id INTEGER PRIMARY KEY,

        alerts INTEGER DEFAULT 1,

        notifications INTEGER DEFAULT 1

    )
    """)


    cursor.execute("""
    CREATE TABLE IF NOT EXISTS alerts(

        id INTEGER PRIMARY KEY AUTOINCREMENT,

        user_id INTEGER,

        coin TEXT,

        target_price REAL

    )
    """)


    conn.commit()
    conn.close()





# =========================
# USERS
# =========================

def create_user(user_id):

    conn = get_connection()
    cursor = conn.cursor()


    cursor.execute(
        """
        INSERT OR IGNORE INTO users(user_id)
        VALUES(?)
        """,
        (
            user_id,
        )
    )


    cursor.execute(
        """
        INSERT OR IGNORE INTO settings(user_id)
        VALUES(?)
        """,
        (
            user_id,
        )
    )


    conn.commit()
    conn.close()





def get_language(user_id):

    conn = get_connection()
    cursor = conn.cursor()


    cursor.execute(
        """
        SELECT language
        FROM users
        WHERE user_id=?
        """,
        (
            user_id,
        )
    )


    result = cursor.fetchone()

    conn.close()


    if result:

        return result[0]


    return "en"





def set_language(user_id, language):

    conn = get_connection()
    cursor = conn.cursor()


    cursor.execute(
        """
        INSERT OR IGNORE INTO users(user_id)
        VALUES(?)
        """,
        (
            user_id,
        )
    )


    cursor.execute(
        """
        UPDATE users
        SET language=?
        WHERE user_id=?
        """,
        (
            language,
            user_id
        )
    )


    conn.commit()
    conn.close()





# =========================
# SETTINGS
# =========================

def get_alerts(user_id):

    conn = get_connection()
    cursor = conn.cursor()


    cursor.execute(
        """
        SELECT alerts
        FROM settings
        WHERE user_id=?
        """,
        (
            user_id,
        )
    )


    result = cursor.fetchone()

    conn.close()


    if result:

        return result[0]


    return 1





def toggle_alerts(user_id):

    current = get_alerts(user_id)


    new_value = 0 if current else 1


    conn = get_connection()
    cursor = conn.cursor()


    cursor.execute(
        """
        INSERT INTO settings(
            user_id,
            alerts
        )

        VALUES(?,?)

        ON CONFLICT(user_id)

        DO UPDATE SET alerts=excluded.alerts
        """,
        (
            user_id,
            new_value
        )
    )


    conn.commit()
    conn.close()


    return new_value





def get_notifications(user_id):

    conn = get_connection()
    cursor = conn.cursor()


    cursor.execute(
        """
        SELECT notifications
        FROM settings
        WHERE user_id=?
        """,
        (
            user_id,
        )
    )


    result = cursor.fetchone()

    conn.close()


    if result:

        return result[0]


    return 1





def toggle_notifications(user_id):

    current = get_notifications(user_id)


    new_value = 0 if current else 1


    conn = get_connection()
    cursor = conn.cursor()


    cursor.execute(
        """
        INSERT INTO settings(
            user_id,
            notifications
        )

        VALUES(?,?)

        ON CONFLICT(user_id)

        DO UPDATE SET notifications=excluded.notifications
        """,
        (
            user_id,
            new_value
        )
    )


    conn.commit()
    conn.close()


    return new_value





# =========================
# FAVORITES
# =========================

def add_favorite(user_id, coin):

    conn = get_connection()
    cursor = conn.cursor()


    cursor.execute(
        """
        INSERT OR IGNORE INTO favorites(
            user_id,
            coin
        )

        VALUES(?,?)
        """,
        (
            user_id,
            coin.upper()
        )
    )


    added = cursor.rowcount > 0


    conn.commit()
    conn.close()


    return added





def get_favorites(user_id):

    conn = get_connection()
    cursor = conn.cursor()


    cursor.execute(
        """
        SELECT coin
        FROM favorites
        WHERE user_id=?
        """,
        (
            user_id,
        )
    )


    rows = cursor.fetchall()


    conn.close()


    return [
        row[0]
        for row in rows
    ]





def remove_favorite(user_id, coin):

    conn = get_connection()
    cursor = conn.cursor()


    cursor.execute(
        """
        DELETE FROM favorites

        WHERE user_id=?

        AND coin=?
        """,
        (
            user_id,
            coin.upper()
        )
    )


    conn.commit()
    conn.close()





# =========================
# PRICE ALERTS
# =========================

def add_alert(user_id, coin, price):

    conn = get_connection()
    cursor = conn.cursor()


    cursor.execute(
        """
        INSERT INTO alerts(
            user_id,
            coin,
            target_price
        )

        VALUES(?,?,?)
        """,
        (
            user_id,
            coin.upper(),
            price
        )
    )


    conn.commit()
    conn.close()





def get_user_alerts(user_id):

    conn = get_connection()
    cursor = conn.cursor()


    cursor.execute(
        """
        SELECT id,coin,target_price
        FROM alerts
        WHERE user_id=?
        """,
        (
            user_id,
        )
    )


    data = cursor.fetchall()


    conn.close()


    return data





def get_all_alerts():

    conn = get_connection()
    cursor = conn.cursor()


    cursor.execute(
        """
        SELECT id,user_id,coin,target_price
        FROM alerts
        """
    )


    data = cursor.fetchall()


    conn.close()


    return data





def delete_alert(user_id, alert_id):

    conn = get_connection()
    cursor = conn.cursor()


    cursor.execute(
        """
        DELETE FROM alerts

        WHERE id=?

        AND user_id=?
        """,
        (
            alert_id,
            user_id
        )
    )


    conn.commit()
    conn.close()





# =========================
# PROFILE
# =========================

def get_favorites_count(user_id):

    return len(
        get_favorites(user_id)
    )





def get_alerts_count(user_id):

    conn = get_connection()
    cursor = conn.cursor()


    cursor.execute(
        """
        SELECT COUNT(*)
        FROM alerts
        WHERE user_id=?
        """,
        (
            user_id,
        )
    )


    count = cursor.fetchone()[0]


    conn.close()


    return count





def get_user_profile(user_id):

    return {

        "user_id": user_id,

        "language": get_language(user_id),

        "favorites": get_favorites_count(user_id),

        "alerts": get_alerts_count(user_id),

        "notifications": get_notifications(user_id)

    }