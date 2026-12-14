import argparse
import sys
import csv
import json
import os

from models import Hub, make_parcel
from algorithms import build_graph, shortest_route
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

    # SUMMARY command
    s = commands.add_parser("summary")
    s.add_argument("path")

    # EXPORT command
    e = commands.add_parser("export")
    e.add_argument("path")
    e.add_argument("output")

    # ROUTE command
    r = commands.add_parser("route")
    r.add_argument("start")
    r.add_argument("end")
    r.add_argument("--roads", default="data/roads.csv")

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

        elif args.command == "export":
            hub, rejected = load_bookings(args.path)

            data = {
                "valid_count": len(hub),
                "rejected": rejected,
                "total_charge": hub.total_revenue(),
                "parcels": [p.to_dict() for p in hub]
            }

            os.makedirs(
                os.path.dirname(args.output) or ".",
                exist_ok=True
            )

            with open(args.output, "w", encoding="utf-8") as f:
                json.dump(data, f, indent=2)

            print(f"Wrote {args.output} ({len(hub)} parcels)")

        elif args.command == "route":
            rows = []

            with open(args.roads, newline="", encoding="utf-8") as f:
                reader = csv.reader(f)
                next(reader)

                for row in reader:
                    if row:
                        rows.append(
                            (row[0], row[1], int(row[2]))
                        )

            graph = build_graph(rows)

            distance, towns = shortest_route(
                graph,
                args.start,
                args.end
            )

            if distance is None:
                print(f"No route from {args.start} to {args.end}")
            else:
                route = " -> ".join(towns)
                print(f"{route} ({distance} km)")

    except FileNotFoundError as e:
        print(f"Error: file not found: {e.filename}", file=sys.stderr)
        return 1

    except ValueError as e:
        print(f"Error: {e}", file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())