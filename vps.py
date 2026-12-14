import argparse
import sys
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
# AI-assisted (Claude), checked by me
def main(argv=None):
    parser = argparse.ArgumentParser()
    commands = parser.add_subparsers(dest="command", required=True)

    s = commands.add_parser("summary")
    s.add_argument("path")

    args = parser.parse_args(argv)

    try:
        if args.command == "summary":
            hub, rejected = load_bookings(args.path)

            print(f"Valid bookings: {len(hub)}")
            print(f"Rejected rows: {len(rejected)}")
            print(f"Total charge: Rs {hub.total_revenue()}")

            counts = {
                "express": 0,
                "fragile": 0,
                "standard": 0
            }

            for p in hub:
                counts[p.service] += 1

            print(
                f"By service: express={counts['express']}, "
                f"fragile={counts['fragile']}, "
                f"standard={counts['standard']}"
            )

    except FileNotFoundError:
        print(f"Error: file not found: {args.path}", file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())