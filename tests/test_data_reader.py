import os
import tempfile

import pytest

from youtube_stats.data_reader import read_csv_files


class TestDataReader:

    def test_read_single_file(self):
        with tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False) as f:
            f.write('title,ctr,retention_rate\n')
            f.write('Video 1,18.2,35\n')
            f.write('Video 2,22.5,28\n')
            temp_file = f.name

        try:
            data = read_csv_files([temp_file])

            assert len(data) == 2
            assert data[0]['title'] == 'Video 1'
            assert data[0]['ctr'] == '18.2'
            assert data[1]['title'] == 'Video 2'
        finally:
            os.unlink(temp_file)

    def test_read_multiple_files(self):
        with tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False) as f1:
            f1.write('title,ctr,retention_rate\n')
            f1.write('Video 1,18.2,35\n')
            temp_file1 = f1.name

        with tempfile.NamedTemporaryFile(mode='w', suffix='.csv', delete=False) as f2:
            f2.write('title,ctr,retention_rate\n')
            f2.write('Video 2,22.5,28\n')
            temp_file2 = f2.name

        try:
            data = read_csv_files([temp_file1, temp_file2])

            assert len(data) == 2
            assert data[0]['title'] == 'Video 1'
            assert data[1]['title'] == 'Video 2'
        finally:
            os.unlink(temp_file1)
            os.unlink(temp_file2)

    def test_file_not_found(self):
        with pytest.raises(FileNotFoundError):
            read_csv_files(['nonexistent.csv'])

    def test_empty_file_list(self):
        data = read_csv_files([])

        assert len(data) == 0
