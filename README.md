# Flight Booking System

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue?logo=python)](https://www.python.org/)
[![Pandas](https://img.shields.io/badge/Pandas-data%20export-150458?logo=pandas)](https://pandas.pydata.org/)
[![Matplotlib](https://img.shields.io/badge/Matplotlib-charts-11557c)](https://matplotlib.org/)

A console-based **Flight Booking System** built with Python. The app guides users through booking single passengers or groups, calculates prices by passenger type and travel class, stores passenger records in JSON, exports reports to CSV and Excel, and creates a chart showing passenger distribution by class.

## Preview

```text
--- Passenger Information Entry ---
Enter 'S' for Single or 'G' for Group (2-6 people): s

--- Entering details for Single Passenger ---
Enter passenger name: Alice Ahmed
Enter passenger ID: P1001
Enter age: 24
Enter passenger type (v: VIP, n: Normal): n
Enter departure location: Amman
Enter destination: Dubai
Enter travel date (YYYY-MM-DD): 2026-07-15
Enter travel class (E: Economy, B: Business, F: First): B
```

## Features

- Book **single passengers** with age validation.
- Book **groups of 2-6 passengers** with a 20% group discount.
- Supports **VIP** and **Normal** passenger pricing.
- Supports **Economy**, **Business**, and **First Class** travel.
- Choose from popular regional and international airlines.
- Automatically suggests a hotel for the selected destination.
- Save and load passenger information as JSON.
- Edit an existing passenger booking type or class.
- Generate a passenger summary table with Pandas.
- Export booking data to:
  - `passenger_info.csv`
  - `passenger_info.xlsx`
- Generate a chart:
  - `passenger_distribution_by_class.png`

## Pricing Rules

### Passenger Type

| Type | Base Price |
| --- | ---: |
| Normal | $100 |
| VIP | $300 |

### Travel Class

| Class | Class Price |
| --- | ---: |
| Economy | $100 |
| Business | $200 |
| First | $300 |

### Discounts and Age Rules

| Rule | Effect |
| --- | --- |
| Passenger under 10 | Base passenger price becomes free |
| Passenger age 10-29 | 10% discount on base passenger price |
| Group booking | 20% discount on base passenger price |
| Single passenger under 18 | Cannot travel alone |
| Group booking | At least one passenger must be 18 or older |

Final passenger total:

```text
total = discounted_base_price + class_price
```

## Tech Stack

- **Python** for the command-line application
- **JSON** for saved passenger records
- **Pandas** for tabular reports
- **Matplotlib** for chart generation
- **OpenPyXL** for Excel export support

## Project Structure

```text
.
├── Booking.py                              # Main flight booking program
├── README.md                               # Project documentation
├── passenger_data/                         # Saved JSON files, created when saving
├── passenger_info.csv                      # Generated CSV report
├── passenger_info.xlsx                     # Generated Excel report
└── passenger_distribution_by_class.png     # Generated class distribution chart
```

Generated files are created after running the program and saving booking data.

## Requirements

- Python 3.8 or newer
- pip

Install the required packages:

```bash
pip install numpy pandas matplotlib openpyxl
```

## Installation

```bash
git clone https://github.com/hamzahmed5/-Flight-Booking.git
cd -Flight-Booking
pip install numpy pandas matplotlib openpyxl
```

## Usage

Run the application:

```bash
python Booking.py
```

On some systems, use:

```bash
python3 Booking.py
```

The program will ask whether you want to load existing data, then guide you through passenger entry, airline selection, booking updates, saving, exporting, and chart generation.

## Example Workflow

1. Start the app with `python Booking.py`.
2. Choose whether to load existing passenger data.
3. Select a single or group booking.
4. Enter passenger details, departure, destination, date, class, and airline.
5. Review the booking summary.
6. Optionally update a passenger's type or class.
7. Save passenger data to a JSON file.
8. Review generated CSV, Excel, and chart outputs.

## Saved Data

Passenger JSON files are saved inside the `passenger_data` folder. Each passenger record includes:

| Field | Description |
| --- | --- |
| `ID` | Internal booking number |
| `Name` | Passenger name |
| `Passenger ID` | User-entered passenger identifier |
| `Type` | VIP or Normal |
| `Age` | Passenger age |
| `Salary` | Base passenger price after discounts |
| `Class Price` | Selected travel class price |
| `Departure` | Departure location |
| `Destination` | Destination |
| `Travel Date` | Date in `YYYY-MM-DD` format |
| `Class` | Economy, Business, or First |
| `Airline` | Selected airline |

## Airlines Included

- Flynas
- Saudi Airlines
- Geo Airlines
- Jordanian Airlines
- Emirates
- Qatar Airways
- Etihad Airways
- Air Arabia
- Oman Air
- Gulf Air
- Royal Air Maroc
- Kuwait Airways
- EgyptAir
- Middle East Airlines (MEA)

## Roadmap

- Add a graphical user interface.
- Add seat selection.
- Add destination-based flight pricing.
- Store data in SQLite instead of JSON files.
- Add unit tests for pricing and validation rules.
- Add PDF ticket generation.
- Add login support for passengers and admins.

## Contributing

Contributions are welcome. You can improve validation, add tests, enhance the booking flow, or build a web interface around the current Python logic.

```bash
git checkout -b feature/my-improvement
git add .
git commit -m "Add my improvement"
git push origin feature/my-improvement
```

## License

No license file has been added yet. Consider adding an open-source license such as MIT if you plan to publish this project publicly.

---

Built with Python for simple, practical flight booking management.
