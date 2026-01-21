from dataclasses import dataclass
from datetime import date

@dataclass
class Room:
    id: int
    number: str
    capacity: int
    price: float


@dataclass
class Reservation:
    id: int
    room_id: int
    guest_name: str
    check_in: date
    check_out: date
