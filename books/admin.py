# from django.contrib import admin
# from .models import Book

# # Register your models here.
# admin.site.register(Book)


from django.contrib import admin
from .models import Book


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "author",
        "isbn",
        "available",
        "publish_date",
    )

    list_filter = (
        "available",
        "publish_date",
    )

    search_fields = (
        "title",
        "author",
        "isbn",
    )

    ordering = (
        "title",
    )