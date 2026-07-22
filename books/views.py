# from django.shortcuts import render
# from django.http import HttpResponse
# from .models import Book

# # Create your views here.
# def home(request):
#     return HttpResponse("Library Project")

# def book_list(request):
#     books = Book.objects.all()
#     context = {
#         "books": books
#     }
#     return render(request, 'books/book_list.html', context)


from django.shortcuts import render, redirect, get_object_or_404
from .models import Book
from .forms import BookForm


def home(request):
    return render(request, "books/home.html")


def book_list(request):
    books = Book.objects.all()

    context = {
        "books": books,
    }

    return render(request, "books/book_list.html", context)


def book_detail(request, id):
    book = get_object_or_404(Book, id=id)

    context = {
        "book": book,
    }

    return render(request, "books/book_detail.html", context)


def book_create(request):

    if request.method == "POST":

        form = BookForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect("book_list")

    else:
        form = BookForm()

    context = {
        "form": form,
    }

    return render(request, "books/book_form.html", context)


def book_update(request, id):

    book = get_object_or_404(Book, id=id)

    if request.method == "POST":

        form = BookForm(request.POST, instance=book)

        if form.is_valid():
            form.save()
            return redirect("book_detail", id=book.id)

    else:
        form = BookForm(instance=book)

    context = {
        "form": form,
        "book": book,
    }

    return render(request, "books/book_form.html", context)


def book_delete(request, id):

    book = get_object_or_404(Book, id=id)

    if request.method == "POST":
        book.delete()
        return redirect("book_list")

    context = {
        "book": book,
    }

    return render(request, "books/book_delete.html", context)