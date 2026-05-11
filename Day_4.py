# file= open("C:/Users/Rakesh/Downloads/sample.txt",'r')
# file= open("C:/Users/Rakesh/Downloads/sample.txt",'w')
# file.write('Favourtie Animes')
# file.write('\nOne Piece')
# file.close()
# file=open("C:/Users/Rakesh/Downloads/sample.txt",'r')
# content=file.read()
# print(content)
# file.close()
# file = open("C:/Users/Rakesh/Downloads/sample.txt", "r")
# for line in file:
#     print(line)
# file.close()

# file = open("C:/Users/Rakesh/Downloads/sample.txt", "a")

# file.write("\nNaruto")

# file.close()
# with open("C:/Users/Rakesh/Downloads/sample.txt", "r") as file:
#     data = file.read()
#     print(data)


import csv
import random

# Create CSV file
with open("students.csv", "w", newline="") as file:
    writer = csv.writer(file)

    writer.writerow(["Name", "Marks"])

    for i in range(1, 11):
        writer.writerow([f"Student_{i}", random.randint(40, 100)])

# Read CSV and collect marks
marks_list = []

with open("students.csv", "r") as file:
    reader = csv.reader(file)

    next(reader)

    for row in reader:
        marks_list.append(int(row[1]))

# Compute stats
total = sum(marks_list)
average = total / len(marks_list)
highest = max(marks_list)
lowest = min(marks_list)

# Print stats
print("Total:", total)
print("Average:", average)
print("Highest:", highest)
print("Lowest:", lowest)

# Write stats to new file
with open("stats.txt", "w") as file:
    file.write(f"Total Marks: {total}\n")
    file.write(f"Average Marks: {average}\n")
    file.write(f"Highest Marks: {highest}\n")
    file.write(f"Lowest Marks: {lowest}\n")

print("Statistics saved successfully")

