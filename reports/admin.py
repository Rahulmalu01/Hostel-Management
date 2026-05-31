from django.contrib import admin

# Reports app does not have models.
# Admin file kept for future report scheduling models.


class ReportsAdminSite:

    site_header = (
        "Reports Administration"
    )

    site_title = (
        "Reports"
    )

    index_title = (
        "Reports Dashboard"
    )