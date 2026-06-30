from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect, get_object_or_404
from .models import Book


# CREATE
def create_book(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        mobile_number = request.POST.get('mobile_number')
        book_name = request.POST.get('book_name')
        author_name = request.POST.get('author_name')

        Book.objects.create(
            name=name,
            mobile_number=mobile_number,
            book_name=book_name,
            author_name=author_name,
        )

        return redirect('list')

    return render(request, 'create.html')


# READ
def list_book(request):
    book = Book.objects.all()
    return render(request, 'list.html', {'book': book})


# UPDATE
def update_book(request, id):
    book = get_object_or_404(Book, id=id)

    if request.method == 'POST':
        book.name = request.POST.get('name')
        book.mobile_number = request.POST.get('mobile_number')
        book.book_name = request.POST.get('book_name')
        book.author_name = request.POST.get('author_name')
        book.save()

        return redirect('list')

    return render(request, 'update.html', {'book': book})


# DELETE
def delete_book(request, id):
    book = get_object_or_404(Book, id=id)

    if request.method == 'POST':
        book.delete()
        return redirect('list')

    return render(request, 'delete.html', {'book': book})