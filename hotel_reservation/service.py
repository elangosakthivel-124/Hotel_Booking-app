from datetime import datetime
from repository import RoomRepository, ReservationRepository

class BookingService:
    @staticmethod
    def book_room(room_id, guest_name, check_in, check_out):
        check_in = datetime.strptime(check_in, "%Y-%m-%d").date()
        check_out = datetime.strptime(check_out, "%Y-%m-%d").date()

        if check_out <= check_in:
            raise ValueError("Check-out must be after check-in")

        if not ReservationRepository.is_room_available(
            room_id, check_in, check_out
        ):
            raise ValueError("Room not available for selected dates")

        ReservationRepository.create_reservation(
            room_id, guest_name, check_in, check_out
        )
