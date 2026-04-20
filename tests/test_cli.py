import pytest
import os
import tempfile
from youtube_stats.cli import validate_files


class TestCLI:

    def test_validate_files_existing(self):
        with tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False) as f:
            f.write('title,ctr,retention_rate\n')
            temp_file = f.name

        try:
            validate_files([temp_file])
        finally:
            os.unlink(temp_file)

    def test_validate_files_nonexistent(self):
        with pytest.raises(FileNotFoundError):
            validate_files(['nonexistent.csv'])

    def test_validate_multiple_files(self):
        with tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False) as f1:
            f1.write('title,ctr,retention_rate\n')
            temp_file1 = f1.name

        with tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False) as f2:
            f2.write('title,ctr,retention_rate\n')
            temp_file2 = f2.name

        try:
            validate_files([temp_file1, temp_file2])
        finally:
            os.unlink(temp_file1)
            os.unlink(temp_file2)

    def test_validate_files_one_missing(self):
        with tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False) as f:
            f.write('title,ctr,retention_rate\n')
            temp_file = f.name

        try:
            with pytest.raises(FileNotFoundError):
                validate_files([temp_file, 'nonexistent.csv'])
        finally:
            os.unlink(temp_file)

    def test_parse_arguments_valid(self):
        """Проверка успешного парсинга аргументов"""
        import sys
        from youtube_stats.cli import parse_arguments

        # Сохраняем оригинальные аргументы
        original_argv = sys.argv

        try:
            # Подменяем sys.argv
            sys.argv = ['prog', '--files', 'file1.csv', 'file2.csv', '--report', 'clickbait']
            args = parse_arguments()

            assert args.files == ['file1.csv', 'file2.csv']
            assert args.report == 'clickbait'
        finally:
            # Восстанавливаем оригинальные аргументы
            sys.argv = original_argv