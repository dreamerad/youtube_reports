from youtube_stats.reports.base import BaseReport


class ClickbaitReport(BaseReport):

    def filter_data(self, data):
        filtered = []
        for row in data:
            try:
                ctr = float(row['ctr'])
                retention = float(row['retention_rate'])
                if ctr > 15 and retention < 40:
                    filtered.append(row)
            except (ValueError, KeyError):
                continue
        return filtered

    def sort_data(self, data):
        pairs = []
        for row in data:
            ctr_value = float(row['ctr'])
            pairs.append((ctr_value, row))

        pairs.sort(reverse=True)

        result = []
        for ctr_value, row in pairs:
            result.append(row)

        return result
    def get_columns(self):
        return ['title', 'ctr', 'retention_rate']