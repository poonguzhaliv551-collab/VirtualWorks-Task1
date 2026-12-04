
import csv
import statistics

# Read raw dataset
with open("raw_data.csv", "r", newline="") as file:
    reader = csv.DictReader(file)
    columns = [col.strip().lower() for col in reader.fieldnames]
    data = []

    for row in reader:
        cleaned_row = {}

        for key, value in row.items():
            if key is not None:
                cleaned_row[key.strip().lower()] = (
                    value.strip() if value is not None else ""
                )

        if len(cleaned_row) == len(columns):
            data.append(cleaned_row)

# Remove duplicate records
unique_data = []

for row in data:
    if row not in unique_data:
        unique_data.append(row)

data = unique_data

# Standardize text
for row in data:
    for key in ["name", "city"]:
        if key in row and row[key]:
            row[key] = row[key].title()

# Handle missing values
for column in columns:
    values = [row[column] for row in data if row[column] != ""]

    if column in ["age", "salary"] and values:
        median = statistics.median([float(v) for v in values])

        for row in data:
            if row[column] == "":
                row[column] = str(int(median))
    else:
        for row in data:
            if row[column] == "":
                row[column] = "Unknown"

# Save cleaned dataset
with open("cleaned_data.csv", "w", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=columns)
    writer.writeheader()
    writer.writerows(data)

# Validation report
with open("validation_report.txt", "w") as file:
    file.write("DATA CLEANING REPORT\n")
    file.write("--------------------\n")
    file.write(f"Total Rows: {len(data)}\n")
    file.write(f"Total Columns: {len(columns)}\n")
    file.write(f"Duplicate Rows: {len(data) - len(unique_data)}\n")

print("Data Cleaning Completed Successfully!")
print("Cleaned dataset saved successfully!")
print("Validation report generated!")
