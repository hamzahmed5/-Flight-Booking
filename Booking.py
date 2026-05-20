import numpy as np
import json
import os
from datetime import datetime
import matplotlib.pyplot as plt
import pandas as pd

# Constants
vip = 300.0
normal = 100.0
economy_class_price = 100.0
business_class_price = 200.0
first_class_price = 300.0
count = 0
list_of_all_info = []

hotel_list = ["Marriott Hotel", "Hilton Hotel", "InterContinental", "Four Seasons", "Ritz-Carlton"]

# Helper function to print passenger details in a clean format
def print_passenger_details(passenger):
    """Helper function to print passenger details in a clean format."""
    print("-" * 40)  # Separator for readability
    print(f"Passenger #{passenger['ID']}")
    print(f"  Name: {passenger['Name']}")
    print(f"  ID: {passenger['Passenger ID']}")
    print(f"  Type: {passenger['Type']}")
    print(f"  Age: {passenger['Age']}")
    print(f"  Base Price: ${passenger['Salary']:.2f}")
    print(f"  Class Price: ${passenger['Class Price']:.2f} ({passenger['Class']} Class)")
    print(f"  Total Price: ${passenger['Salary'] + passenger['Class Price']:.2f}")
    print(f"  Departure: {passenger['Departure']}")
    print(f"  Destination: {passenger['Destination']}")
    print(f"  Travel Date: {passenger['Travel Date']}")
    print(f"  Airline: {passenger['Airline']}")
    print("-" * 40)  # Final separator

def calculate_salary(Type, age, travel_class, discount=1.0):
    base_salary = vip if Type == "v" else normal
    class_price = 0.0

    if travel_class == "E":
        class_price = economy_class_price
    elif travel_class == "B":
        class_price = business_class_price
    elif travel_class == "F":
        class_price = first_class_price

    if age < 10:
        return 0, class_price
    elif 10 <= age < 30:
        base_salary *= 0.9

    return base_salary * discount, class_price

def choose_airline():
    airlines = ["Flynas", "Saudi Airlines", "Geo Airlines", "Jordanian Airlines",
                "Emirates", "Qatar Airways", "Etihad Airways", "Air Arabia",
                "Oman Air", "Gulf Air", "Royal Air Maroc", "Kuwait Airways",
                "EgyptAir", "Middle East Airlines (MEA)"]
    print("Choose which airline you want to board:")
    for i in range(len(airlines)):
        print(f"{i + 1} - {airlines[i]}")
    while True:
        airline_choice = input("Enter the number that matches your preferred airline: ")
        if airline_choice.isdigit() and 1 <= int(airline_choice) <= len(airlines):
            airline_choice = int(airline_choice)
            print(f"You have chosen {airlines[airline_choice - 1]}.")
            return airlines[airline_choice - 1]
        else:
            print("Invalid choice. Please select a valid airline.")

def random_hotel(dest, year, month, day):
    random_index = (year * month * day) % 5
    print(f"A random hotel suggestion for your destination ({dest}): {hotel_list[random_index]}")

def change_booking(passenger):
    print("\n--- Change Booking Details ---")
    print(f"Current details for {passenger['Name']}:")
    print_passenger_details(passenger)

    new_type = input("Enter new type (v: VIP, n: Normal): ").lower().strip()
    if new_type not in ["v", "n"]:
        print("Invalid type entered. Please enter 'v' or 'n'.")
        return

    new_class = input("Enter new class (E: Economy, B: Business, F: First): ").upper().strip()
    if new_class not in ["E", "B", "F"]:
        print("Invalid class entered. Please enter 'E', 'B', or 'F'.")
        return

    passenger['Type'] = "VIP" if new_type == "v" else "Normal"
    passenger['Class'] = {"E": "Economy", "B": "Business", "F": "First"}[new_class]
    salary, class_price = calculate_salary(new_type, passenger["Age"], new_class)
    passenger['Salary'] = salary
    passenger['Class Price'] = class_price
    print("\nBooking updated successfully!")
    print_passenger_details(passenger)

def save_passenger_info(directory, filename):
    if not filename.endswith('.json'):
        filename += '.json'

    filepath = os.path.join(os.getcwd(), directory)
    if not os.path.exists(filepath):
        os.makedirs(filepath)
    full_path = os.path.join(filepath, filename)

    with open(full_path, 'w') as file:
        json.dump(list_of_all_info, file, indent=4)
    print(f"Successfully saved {len(list_of_all_info)} passengers to {full_path}")

def load_passenger_info(directory, filename):
    global list_of_all_info, count

    if not filename.endswith('.json'):
        filename += '.json'

    filepath = os.path.join(os.getcwd(), directory, filename)

    if os.path.exists(filepath):
        with open(filepath, 'r') as file:
            try:
                loaded_data = json.load(file)
                if isinstance(loaded_data, list):
                    list_of_all_info = loaded_data
                    count = len(list_of_all_info)
                    print(f"Successfully loaded {count} passengers from {filepath}")
                else:
                    print(f"Error: File does not contain valid passenger data (expected a list)")
                    list_of_all_info = []
                    count = 0
            except json.JSONDecodeError:
                print(f"Error: The file '{filepath}' contains invalid JSON data.")
                list_of_all_info = []
                count = 0
    else:
        print(f"File '{filepath}' does not exist. Starting with empty passenger list.")
        list_of_all_info = []
        count = 0

def get_valid_input(prompt, valid_options):
    while True:
        user_input = input(prompt).strip().lower()
        if user_input in valid_options:
            return user_input
        print(f"Invalid input. Please enter one of the following: {', '.join(valid_options)}")

def get_valid_age(prompt):
    while True:
        age_input = input(prompt).strip()
        if age_input.isdigit():
            return int(age_input)
        print("Invalid input. Please enter a valid age as a number.")

def get_valid_date(prompt):
    while True:
        date_input = input(prompt).strip()
        try:
            year, month, day = map(int, date_input.split('-'))
            datetime(year, month, day)  # This will raise an error if the date is invalid
            return year, month, day
        except ValueError:
            print("Invalid date format. Please enter the date in YYYY-MM-DD format.")

# Ask if the user wants to load existing data or start new
load_data = get_valid_input("Do you want to load existing data? (yes/no): ", ["yes", "no"])

if load_data == "yes":
    save_directory = "passenger_data"
    save_filename = input("Enter the filename to load passenger information: ").strip()
    load_passenger_info(save_directory, save_filename)

# Main loop
while True:
    print("\n--- Passenger Information Entry ---")

    entry_type = get_valid_input("Enter 'S' for Single or 'G' for Group (2-6 people): ", ["s", "g"])

    if entry_type == "g":
        group_size = get_valid_input("Enter group size (2-6): ", [str(i) for i in range(2, 7)])
        group_size = int(group_size)

        group_details = []
        for i in range(group_size):
            print(f"\n--- Enter details for Passenger {i + 1} in Group ---")
            name = input("Enter passenger name: ").strip()
            passenger_id = input("Enter passenger ID: ").strip()
            age = get_valid_age("Enter age: ")

            group_details.append({"Name": name, "Age": age, "ID": passenger_id})

        if not any(member["Age"] >= 18 for member in group_details):
            print("At least one group member must be 18 years old or older.")
            continue

        print("\n--- Group Members ---")
        for i, member in enumerate(group_details, 1):
            print(f"Passenger {i}: {member['Name']}, Age: {member['Age']}, ID: {member['ID']}")

        Type = get_valid_input("Enter group type (v: VIP, n: Normal): ", ["v", "n"])
        group_discount = 0.8  # 20% discount for group members

        departure = input("Enter departure location for the group: ").strip()
        destination = input("Enter destination for the group: ").strip()
        year, month, day = get_valid_date("Enter travel date for the group (YYYY-MM-DD): ")

        travel_class = get_valid_input("Enter travel class for the group (E: Economy, B: Business, F: First): ", ["e", "b", "f"])
        class_map = {"e": "Economy", "b": "Business", "f": "First"}

        chosen_airline = choose_airline()

        for member in group_details:
            salary, class_price = calculate_salary(Type, member["Age"], travel_class.upper(), discount=group_discount)
            count += 1

            passenger_info = {
                "ID": count,
                "Name": member["Name"],
                "Passenger ID": member["ID"],
                "Type": "VIP" if Type == "v" else "Normal",
                "Age": member["Age"],
                "Salary": salary,
                "Class Price": class_price,
                "Departure": departure,
                "Destination": destination,
                "Travel Date": f"{year}-{month:02d}-{day:02d}",
                "Class": class_map[travel_class],
                "Airline": chosen_airline
            }

            list_of_all_info.append(passenger_info)
            print("\nPassenger added successfully!")
            print_passenger_details(passenger_info)

        random_hotel(destination, year, month, day)

    elif entry_type == "s":
        print("\n--- Entering details for Single Passenger ---")
        name = input("Enter passenger name: ").strip()
        passenger_id = input("Enter passenger ID: ").strip()
        age = get_valid_age("Enter age: ")

        if age < 18:
            print("Passengers under 18 years old are not allowed to travel alone.")
            continue

        Type = get_valid_input("Enter passenger type (v: VIP, n: Normal): ", ["v", "n"])
        departure = input("Enter departure location: ").strip()
        destination = input("Enter destination: ").strip()
        year, month, day = get_valid_date("Enter travel date (YYYY-MM-DD): ")

        travel_class = get_valid_input("Enter travel class (E: Economy, B: Business, F: First): ", ["e", "b", "f"])
        class_map = {"e": "Economy", "b": "Business", "f": "First"}

        salary, class_price = calculate_salary(Type, age, travel_class.upper())
        count += 1

        chosen_airline = choose_airline()

        passenger_info = {
            "ID": count,
            "Name": name,
            "Passenger ID": passenger_id,
            "Type": "VIP" if Type == "v" else "Normal",
            "Age": age,
            "Salary": salary,
            "Class Price": class_price,
            "Departure": departure,
            "Destination": destination,
            "Travel Date": f"{year}-{month:02d}-{day:02d}",
            "Class": class_map[travel_class],
            "Airline": chosen_airline
        }

        list_of_all_info.append(passenger_info)
        print("\nPassenger added successfully!")
        print_passenger_details(passenger_info)

        random_hotel(destination, year, month, day)

    end_loop = get_valid_input("Do you want to add more passengers? (yes/no): ", ["yes", "no"])
    if end_loop == "no":
        break

# Display passenger list summary
print("\n=== Passenger List Summary ===")
print(f"Total Passengers: {count}")
if list_of_all_info:
    print("\nDetails:")
    for passenger in list_of_all_info:
        print_passenger_details(passenger)
else:
    print("No passengers were added.")

# Allow changing booking details
change = get_valid_input("Do you want to change the class or type for any passenger? (yes/no): ", ["yes", "no"])
if change == "yes":
    passenger_id = input("Enter the Passenger ID of the passenger you want to change: ").strip()
    for passenger in list_of_all_info:
        if passenger["Passenger ID"] == passenger_id:
            change_booking(passenger)
            break
    else:
        print("Passenger ID not found.")

# Save passenger information to a file
save_directory = "passenger_data"
save_filename = input("Enter the filename to save passenger information: ").strip()
save_passenger_info(save_directory, save_filename)

# Optionally load passenger information from a file
load_filename = get_valid_input("Do you want to load the saved data? (yes/no): ", ["yes", "no"])

if load_filename == "yes":
    load_passenger_info(save_directory, save_filename)

    # Print the loaded passenger list
    print("\n=== Loaded Passenger List ===")
    print(f"Total Passengers: {count}")
    if list_of_all_info:
        print("\nDetails:")
        for passenger in list_of_all_info:
            print_passenger_details(passenger)
    else:
        print("No passengers were loaded.")
else:
    print("No file to load. Continuing without loading.")

# Create a DataFrame from the passenger list using Pandas
df = pd.DataFrame(list_of_all_info)
print("\nPassenger DataFrame:")
print(df)

# Plotting the distribution of passengers by travel class
class_counts = df['Class'].value_counts()

# Create the bar plot
plt.figure(figsize=(8, 6))
class_counts.plot(kind='bar', color=['skyblue', 'orange', 'green'])
plt.title('Number of Passengers by Travel Class')
plt.xlabel('Travel Class')
plt.ylabel('Number of Passengers')
plt.xticks(rotation=0)
plt.grid(axis='y', linestyle='--', alpha=0.7)

# Show the plot
plt.tight_layout()
plt.savefig('passenger_distribution_by_class.png')  # Save the plot as an image
plt.show()

print("Passenger distribution plot saved as 'passenger_distribution_by_class.png'")

# Save the DataFrame to a CSV file
df.to_csv('passenger_info.csv', index=False)
print("Passenger information saved to 'passenger_info.csv'")

# Save the DataFrame to an Excel file
df.to_excel('passenger_info.xlsx', index=False)
print("Passenger information saved to 'passenger_info.xlsx'")

# Read and display the Excel file
excel_file_path = 'passenger_info.xlsx'
df = pd.read_excel(excel_file_path)
print("\nContents of the Excel file:")
print(df)