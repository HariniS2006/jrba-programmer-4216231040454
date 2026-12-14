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

    # AI-assisted (Claude), checked by me
    def to_dict(self):
        return {
            "parcel_id": self.parcel_id,
            "sender": self.sender,
            "destination": self.destination,
            "service": self.service,
            "weight_kg": self.weight_kg,
            "charge": self.charge()
        }

    def __repr__(self):
        return f"{type(self).__name__}('{self.parcel_id}', '{self.destination}', {self.weight_kg} kg, {self.status})"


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


# AI-assisted (Claude), checked by me
SERVICES = {
    "standard": StandardParcel,
    "express": ExpressParcel,
    "fragile": FragileParcel
}


def make_parcel(parcel_id, sender, destination, weight_kg, service):
    key = service.strip().lower()

    if key not in SERVICES:
        raise ValueError(f"Unknown service: {service}")

    return SERVICES[key](parcel_id, sender, destination, weight_kg)
# AI-assisted (Claude), checked by me
class Hub:
    def __init__(self, name):
        self.name = name
        self.parcels = {}

    def add(self, parcel):
        if parcel.parcel_id in self.parcels:
            raise ValueError(f"Duplicate parcel id: {parcel.parcel_id}")

        self.parcels[parcel.parcel_id] = parcel

    def find(self, parcel_id):
        return self.parcels.get(parcel_id)

    def __len__(self):
        return len(self.parcels)

    def __iter__(self):
        return iter(self.parcels.values())

    # AI-assisted (Claude), checked by me
    def parcels_for(self, destination):
        result = []

        for p in self:
            if p.destination == destination:
                result.append(p)

        return result

    # AI-assisted (Claude), checked by me
    def count_by_status(self):
        counts = {}

        for p in self:
            if p.status not in counts:
                counts[p.status] = 0

            counts[p.status] += 1

        return counts

    # AI-assisted (Claude), checked by me
    def total_revenue(self):
        total = 0

        for p in self:
            if p.status != "RETURNED":
                total += p.charge()

        return total