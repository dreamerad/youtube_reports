from tabulate import tabulate


def format_report(data, columns):
    if not data:
        return "No data found for this report."

    table_data = []
    for row in data:
        table_row = []
        for column in columns:
            table_row.append(row.get(column, ''))
        table_data.append(table_row)

    return tabulate(table_data, headers=columns, tablefmt='grid')


def print_report(data, columns):
    output = format_report(data, columns)
    print(output)
