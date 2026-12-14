import csv
from models import Hub, make_parcel
# AI-assisted (Claude), checked by me
def load_bookings(path):
    hub = Hub("Tiruchirappalli")
    rejected = []

    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.reader(f)
        next(reader)

        for line, row in enumerate(reader, start=2):

            if not row:
                continue

            values = [v.strip() for v in row]

            try:
                if len(values) != 5:
                    raise ValueError("Expected 5 values")

                parcel_id = values[0]
                sender = values[1]
                destination = values[2]
                weight = float(values[3])
                service = values[4]

                parcel = make_parcel(
                    parcel_id,
                    sender,
                    destination,
                    weight,
                    service
                )

                hub.add(parcel)

            except ValueError as e:
                rejected.append({
                    "line": line,
                    "reason": str(e)
                })

    return hub, rejected