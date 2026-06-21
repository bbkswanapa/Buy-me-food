from django.contrib import admin
from .models import TXN



@admin.register(TXN)
class TXNAdmin(admin.ModelAdmin):
    list_display = (
        "id",
        "name",
        "full_name",
        "phone",
        "product",
        "status",
        "txn_id",
        "pidx",
        "created_at",
    )

    list_filter = (
        "status",
        "created_at",
        "updated_at",
    )

    search_fields = (
        "name",
        "full_name",
        "phone",
        "txn_id",
        "pidx",
    )

    readonly_fields = (
        "created_at",
        "updated_at",
    )

    ordering = ("-created_at",)

    fieldsets = (
        ("Customer Information", {
            "fields": (
                "full_name",
                "phone",
                "location",
            )
        }),
        ("Product Information", {
            "fields": (
                "product",
                "qty",
                "amount",
            )
        }),
        ("Transaction Information", {
            "fields": (
                "name",
                "status",
                "txn_id",
                "pidx",
            )
        }),
        ("Timestamps", {
            "fields": (
                "created_at",
                "updated_at",
            )
        }),
    )
