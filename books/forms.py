# from django import forms
# from .models import Book

# class ListForm(forms.ModelForm):
#     class Meta:
#         model = Book
#         fields = [
#             "title", 
#             "author", 
#             "description", 
#             "isbn", 
#             "publish_date", 
#             "number_of_pages", 
#             "available", 
#             "created_at",
#         ]


from django import forms
from .models import Book


class BookForm(forms.ModelForm):

    class Meta:
        model = Book

        fields = [
            "title",
            "author",
            "description",
            "isbn",
            "publish_date",
            "number_of_pages",
            "available",
        ]

        widgets = {
            "title": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Book Title"
            }),

            "author": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Author Name"
            }),

            "description": forms.Textarea(attrs={
                "class": "form-control",
                "rows": 5,
                "placeholder": "Book Description"
            }),

            "isbn": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "ISBN Number"
            }),

            "publish_date": forms.DateInput(attrs={
                "class": "form-control",
                "type": "date"
            }),

            "number_of_pages": forms.NumberInput(attrs={
                "class": "form-control",
                "placeholder": "Number of Pages"
            }),

            "available": forms.CheckboxInput(attrs={
                "class": "form-check-input"
            }),
        }