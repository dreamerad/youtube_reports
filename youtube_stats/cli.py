import argparse


def parse_arguments():
    parser = argparse.ArgumentParser(
        description='YouTube video statistics report generator'
    )

    parser.add_argument(
        '--files',
        nargs='+',
        required=True,
        help='List of CSV files with video statistics'
    )

    parser.add_argument(
        '--report',
        required=True,
        help='Report type (e.g., clickbait)'
    )

    return parser.parse_args()


def validate_files(file_paths):
    import os

    for file_path in file_paths:
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"File not found: {file_path}")
