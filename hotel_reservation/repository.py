from datetime import date
from db import get_db

class RoomRepository:
    @staticmethod
    def add_room(number, capacity, price):
        with get_db() as db:
            db.execute(
                "INSERT INTO rooms (number, capacity, price) VALUES (?, ?, ?)",
                (number, capacity, price)
            )

    @staticmethod
    def list_rooms():
        with get_db() as db:
            return db.execute("SELECT * FROM rooms").fetchall()


class ReservationRepository:
    @staticmethod
    def is_room_available(room_id, check_in, check_out):
        with get_db() as db:
            result = db.execute("""
                SELECT 1 FROM reservations
                WHERE room_id = ?
                AND NOT (check_out <= ? OR check_in >= ?)
            """, (room_id, check_in, check_out)).fetchone()
            return result is None

    @staticmethod
    def create_reservation(room_id, guest_name, check_in, check_out):
        with get_db() as db:
            db.execute("""
                INSERT INTO reservations (room_id, guest_name, check_in, check_out)
                VALUES (?, ?, ?, ?)
            """, (room_id, guest_name, check_in, check_out))

    @staticmethod
    def list_reservations():
        with get_db() as db:
            return db.execute("""
                SELECT r.id, rooms.number, r.guest_name, r.check_in, r.check_out
                FROM reservations r
                JOIN rooms ON rooms.id = r.room_id
            """).fetchall()
