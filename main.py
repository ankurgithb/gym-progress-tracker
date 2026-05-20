import csv 
import os
import pandas as pd #type: ignore

choice = input("Do you want to add new data(Yes/No): ").lower()

if choice == "yes":

    file_name = "gym_data.csv"

    headers = ["Date", "Weight", "Calories", "Protein", "Workout"]
    user_data = input("Enter the date(e.g. 2025-01-20): ")
    user_protein = input("Enter amount of protein: ")
    user_weight = input("Enter body weight: ")
    user_calories = input("Enter total calories: ")
    user_workout= input("Enter today's workout split: ")

    file_exists = os.path.isfile(file_name)

    with open(file_name, mode ="a", newline="", encoding='utf-8') as file:
        writer = csv.writer(file)

        if not file_exists:
            writer.writerow(headers)

        writer.writerow([user_data, user_weight, user_calories, user_protein, user_workout])        

df = pd.read_csv("gym_data.csv")
print(df)

Avg_cal = df["Calories"].mean()
print("Average calories = ", Avg_cal)

Avg_wt = df["Weight"].mean()
print("Average weight = ", Avg_wt)

Avg_pt = df["Protein"].mean()
print("Average protein = ", Avg_pt)


