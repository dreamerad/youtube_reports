from youtube_stats.cli import parse_arguments, validate_files
from youtube_stats.data_reader import read_csv_files
from youtube_stats.formatter import print_report
from youtube_stats.reports.registry import ReportRegistry


def main():
    try:
        args = parse_arguments()
        validate_files(args.files)
        data = read_csv_files(args.files)
        report = ReportRegistry.get_report(args.report)
        result = report.generate(data)
        columns = report.get_columns()
        print_report(result, columns)

    except FileNotFoundError as e:
        print(f"Error: {e}")
        exit(1)
    except ValueError as e:
        print(f"Error: {e}")
        exit(1)
    except Exception as e:
        print(f"Unexpected error: {e}")
        exit(1)


if __name__ == '__main__':
    main()
