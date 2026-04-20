from youtube_stats.reports.clickbait import ClickbaitReport


class ReportRegistry:
    _reports = {
        'clickbait': ClickbaitReport,
    }

    @classmethod
    def get_report(cls, report_name):
        report_class = cls._reports.get(report_name)
        if not report_class:
            available = ', '.join(cls._reports.keys())
            raise ValueError(
                f"Report '{report_name}' not found. Available reports: {available}"
            )
        return report_class()

    @classmethod
    def register(cls, name, report_class):
        cls._reports[name] = report_class

    @classmethod
    def list_reports(cls):
        return list(cls._reports.keys())
