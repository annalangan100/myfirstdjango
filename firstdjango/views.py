from django.http import HttpResponse
from django.shortcuts import render, get_object_or_404
from .models import *

# Create your views here.

def index(request):
    return render(request, 'index.html')

def contact(request):
    return render(request, 'contact.html')

def view_all_books(request):
    books = Book.objects.all()
    return render(request, 'all_books.html', {'books': books})

def view_single_book(request, book_id):
    single_book = get_object_or_404(Book, id=book_id)
    return render(request, 'single_book.html', {'book': single_book})

def view_books_by_year(request, year):
    books = Book.objects.filter(year=year)

    context = {
        'year': year,
        'books': books
    }
    return render(request, 'books/books_by_year.html', context)

def view_books_by_category(request, category):
    by_category = Book.objects.filter(category=category)
    return render(request, 'books/books_by_year.html', {
        'books': by_category,
        'category': category,
        'is_category_view': True
    })

def view_books_by_category_and_year(request, category, year):
    # Filter on both category and year
    books = Book.objects.filter(category=category, year=year)

    # Reuse the same template
    return render(request, 'books/books_by_year.html', {
        'books': books,
        'category': category,
        'year': year,
        'is_category_view': True,
        'is_year_view': True
    })