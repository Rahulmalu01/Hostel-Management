import pandas as pd


class ExcelExportService:

    @staticmethod
    def export(
        queryset,
        filename
    ):

        data = list(
            queryset.values()
        )

        return pd.DataFrame(
            data
        )