#!/usr/bin/env python3

import csv

def get_miles_driven():
    while (miles_driven := float(input("Enter miles driven:\t"))) <= 0:                    
        print("Entry must be greater than zero. Please try again.\n")       
    return miles_driven

def get_gallons_used():
    while (gallons_used := float(input("Enter gallons of gas:\t"))) <= 0:                    
        print("Entry must be greater than zero. Please try again.\n")
    return gallons_used

def read_file():
    trips = []
    with open("trips.csv", "r", newline="") as file:
        reader = csv.reader(file)
        for row in reader:
            trips.append(row)
    return trips

def write_file(trips):
    with open("trips.csv", "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerows(trips)

def display_trips(trips):
    print("Distance\tGallons\t\tMPG")
    for trip in trips:
        print(f"{trip[0]}\t\t{trip[1]}\t\t{trip[2]}")
    print()

def main():
    # display a welcome message
    print("The Miles Per Gallon program")
    print()

    trips = read_file()
    display_trips(trips)

    more = "y"
    while more.lower() == "y":
        miles_driven = get_miles_driven()
        gallons_used = get_gallons_used()

        mpg = round((miles_driven / gallons_used), 2)

        trips.append([miles_driven, gallons_used, mpg])

        print(f"Miles Per Gallon:\t{mpg}")
        print()

        write_file(trips)
        display_trips(trips)

        more = input("More entries? (y or n): ")

    print("Bye!")


if __name__ == "__main__":
    main()