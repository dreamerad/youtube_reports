import csv


def read_csv_files(file_paths):
    all_data = []

    for file_path in file_paths:
        try:
            with open(file_path, 'r', encoding='utf-8') as file:
                reader = csv.DictReader(file)
                for row in reader:
                    all_data.append(row)
        except FileNotFoundError:
            raise FileNotFoundError(f"File not found: {file_path}")

    return all_data
