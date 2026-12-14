# Vaigai Parcel Service

## How to run

1. Clone the repository:
```
git clone https://github.com/HariniS2006/jrba-programmer-4216231040454
cd jrba-programmer-4216231040454
```

2. Create a virtual environment:
```
python -m venv .venv
```

3. Activate the virtual environment

**Windows:**

```bash
.venv\Scripts\activate
```

**Mac/Linux:**

```bash
source .venv/bin/activate
```

4. Install the required packages:
```
pip install -r requirements.txt
```

5. Run the tests:
```
python -m pytest
```

**Requirement:** Python 3.10 or newer.

## Commands

| Command | What it does | Exit codes |
|---|---|---|
| `python vps.py summary data/bookings.csv` | Shows the valid bookings, rejected bookings, total charges and service-wise parcel count. | 0 – Success, 1 – Error |
| `python vps.py export data/bookings.csv out/report.json` | Saves the parcel and booking details in a JSON file. | 0 – Success, 1 – Error |
| `python vps.py route Tiruchirappalli Madurai` | Finds the shortest route and displays the distance between the two towns. | 0 – Success, 1 – Error |

**Note:** If no route is available, the program displays a message but still returns exit code 0.