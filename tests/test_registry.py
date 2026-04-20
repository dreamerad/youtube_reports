import pytest
from youtube_stats.reports.registry import ReportRegistry
from youtube_stats.reports.clickbait import ClickbaitReport


class TestReportRegistry:

    def test_get_report_existing(self):
        report = ReportRegistry.get_report('clickbait')

        assert isinstance(report, ClickbaitReport)

    def test_get_report_nonexistent(self):
        with pytest.raises(ValueError) as exc_info:
            ReportRegistry.get_report('nonexistent')

        assert 'nonexistent' in str(exc_info.value)
        assert 'Available reports' in str(exc_info.value)

    def test_list_reports(self):
        reports = ReportRegistry.list_reports()

        assert 'clickbait' in reports
        assert isinstance(reports, list)

