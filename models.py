import re
import math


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

    def billable_kg(self):
        return max(math.ceil(self.weight_kg), 1)

    def charge(self):
        raise NotImplementedError

    def advance(self):
        steps = {
            "BOOKED": "IN_TRANSIT",
            "IN_TRANSIT": "OUT_FOR_DELIVERY",
            "OUT_FOR_DELIVERY": "DELIVERED"
        }

        if self.status not in steps:
            raise InvalidStatusError("Cannot move from " + self.status)

        self.status = steps[self.status]
        self.history.append(self.status)

    def mark_returned(self):
        if self.status not in ("IN_TRANSIT", "OUT_FOR_DELIVERY"):
            raise InvalidStatusError("Cannot return from " + self.status)

        self.status = "RETURNED"
        self.history.append(self.status)


class StandardParcel(Parcel):
    service = "standard"

    def charge(self):
        return 40 + 20 * self.billable_kg()


class ExpressParcel(Parcel):
    service = "express"

    def charge(self):
        return 60 + 30 * self.billable_kg()


class FragileParcel(StandardParcel):
    service = "fragile"

    def charge(self):
        return super().charge() + 25