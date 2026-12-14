import re


class InvalidStatusError(Exception):
    pass


class Parcel:
    def __init__(self, parcel_id, sender, destination, weight_kg):

        if not sender.strip():
            raise ValueError("Sender cannot be empty")

        if not destination.strip():
            raise ValueError("Destination cannot be empty")

        if type(weight_kg) not in (int, float):
            raise ValueError("Weight must be a number")

        if not 0 < weight_kg <= 30:
            raise ValueError("Weight must be more than 0 and at most 30 kg")

        # AI-assisted (Claude), checked by me
        if not re.fullmatch(r"VPS[0-9]{4}", parcel_id):
            raise ValueError("Parcel ID must be VPS followed by exactly 4 digits")

        self.parcel_id = parcel_id
        self.sender = sender
        self.destination = destination
        self.weight_kg = weight_kg
        self.status = "BOOKED"
        self.history = ["BOOKED"]