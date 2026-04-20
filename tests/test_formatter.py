from youtube_stats.formatter import format_report, print_report


class TestFormatter:

    def test_format_report_with_data(self):
        data = [
            {'title': 'Video 1', 'ctr': '18.2', 'retention_rate': '35'},
            {'title': 'Video 2', 'ctr': '22.5', 'retention_rate': '28'},
        ]
        columns = ['title', 'ctr', 'retention_rate']

        result = format_report(data, columns)

        assert 'Video 1' in result
        assert 'Video 2' in result
        assert '18.2' in result

    def test_format_report_empty_data(self):
        data = []
        columns = ['title', 'ctr']

        result = format_report(data, columns)

        assert result == "No data found for this report."

    def test_format_report_missing_columns(self):

        data = [{'title': 'Video 1'}]
        columns = ['title', 'ctr', 'retention_rate']

        result = format_report(data, columns)

        assert 'Video 1' in result

    def test_print_report(self, capsys):
        data = [{'title': 'Test Video', 'views': '1000'}]
        columns = ['title', 'views']

        print_report(data, columns)
        captured = capsys.readouterr()

        assert 'Test Video' in captured.out
        assert '1000' in captured.out