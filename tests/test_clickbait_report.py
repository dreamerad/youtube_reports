from youtube_stats.reports.clickbait import ClickbaitReport


class TestClickbaitReport:

    def test_filter_data_with_valid_clickbait(self):
        report = ClickbaitReport()
        data = [
            {'title': 'Video 1', 'ctr': '18.2', 'retention_rate': '35'},
            {'title': 'Video 2', 'ctr': '9.5', 'retention_rate': '82'},
            {'title': 'Video 3', 'ctr': '22.5', 'retention_rate': '28'},
        ]

        result = report.filter_data(data)

        assert len(result) == 2
        assert result[0]['title'] == 'Video 1'
        assert result[1]['title'] == 'Video 3'

    def test_filter_data_no_clickbait(self):
        report = ClickbaitReport()
        data = [
            {'title': 'Video 1', 'ctr': '9.5', 'retention_rate': '82'},
            {'title': 'Video 2', 'ctr': '14.2', 'retention_rate': '68'},
        ]

        result = report.filter_data(data)

        assert len(result) == 0

    def test_filter_data_boundary_values(self):
        report = ClickbaitReport()
        data = [
            {'title': 'Video 1', 'ctr': '15.0', 'retention_rate': '40.0'},
            {'title': 'Video 2', 'ctr': '15.1', 'retention_rate': '39.9'},
            {'title': 'Video 3', 'ctr': '16.0', 'retention_rate': '39.0'},
        ]

        result = report.filter_data(data)

        assert len(result) == 2

    def test_sort_data_descending_by_ctr(self):
        report = ClickbaitReport()
        data = [
            {'title': 'Video 1', 'ctr': '18.2', 'retention_rate': '35'},
            {'title': 'Video 2', 'ctr': '25.0', 'retention_rate': '22'},
            {'title': 'Video 3', 'ctr': '19.0', 'retention_rate': '38'},
        ]

        result = report.sort_data(data)

        assert result[0]['ctr'] == '25.0'
        assert result[1]['ctr'] == '19.0'
        assert result[2]['ctr'] == '18.2'

    def test_get_columns(self):
        report = ClickbaitReport()

        columns = report.get_columns()

        assert columns == ['title', 'ctr', 'retention_rate']

    def test_generate_full_report(self):
        report = ClickbaitReport()
        data = [
            {'title': 'Video 1', 'ctr': '18.2', 'retention_rate': '35'},
            {'title': 'Video 2', 'ctr': '9.5', 'retention_rate': '82'},
            {'title': 'Video 3', 'ctr': '25.0', 'retention_rate': '22'},
        ]

        result = report.generate(data)

        assert len(result) == 2
        assert result[0]['title'] == 'Video 3'
        assert result[1]['title'] == 'Video 1'
