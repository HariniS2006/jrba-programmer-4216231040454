class InvalidStatusError(Exception):
    pass


class Parcel:
    def __init__(self, parcel_id, sender, destination, weight_kg):
        self.parcel_id = parcel_id
        self.sender = sender
        self.destination = destination
        self.weight_kg = weight_kg
        self.status = "BOOKED"
        self.history = ["BOOKED"]