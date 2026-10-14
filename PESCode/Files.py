import csv

csv_file_path = 'Data.csv'


data_as_dicts = []


with open(csv_file_path, mode='r', encoding='utf-8', newline='') as file:

    csv_reader = csv.DictReader(file)

    for row in csv_reader:

        data_as_dicts.append(dict(row))

print(data_as_dicts)
