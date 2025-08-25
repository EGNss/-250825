from django.shortcuts import render, HttpResponse
from .forms import BookForm
from .models import Book
import asyncio

async def book_list(request):
    books = await Book.objects.all()
    return render(request)

async def book_create(request):
    new_books = await Book.objects.

async def create_person():
    person = await Book.objects.acreate(title="Война и мир", author="Лев Николаевич Толстой", published_year="0", genre="non-fiction")
    print(person.title)

asyncio.run(create_person())

# people = Book.objects.all()[:5]
# for  books in book:
#     print(f"{books.title}")                                     

def index(request):
    bookform=BookForm()
    if request.method=='POST':
        bookform=BookForm(request.POST)
        if bookform.is_valid():
            bookform.save()
            title=bookform.cleaned_data['title']
            author=bookform.cleaned_data['author']
            published_year=bookform.cleaned_data['published_year']
            is_available=bookform.cleaned_data['is_available']
            genre=bookform.cleaned_data['genre']
            return HttpResponse(f'Информация о книге: название-{title}, автор-{author}, год публикации-{published_year}, доступна-{is_available}, жанр-{genre}')
    return render(request,'index.html', {'form':bookform})

def filter(request):
    books=Book.objects.all()
    after2010=books.filter(published_year__gt=2010)
    after2010_list=after2010.values_list()

    fantasy_books=books.filter(genre='fantasy')
    available=fantasy_books.filter(is_available=True)
    available_list=available.values_list()

    Science_Fiction=books.filter(genre='sci-fi')
    Science_Fiction_count=len(Science_Fiction)

    sorted_books=books.order_by('published_year')
    old_books=sorted_books[0:3]
    old_books_list=old_books.values_list()

    available2000=books.filter(published_year__lt=2000).update(is_available=False)
    
    not_available=books.filter(is_available=False)
    not_available_list=not_available.values_list()

    form={'after2010_list':after2010_list,
          'available_list':available_list,
          'Science_Fiction_count':Science_Fiction_count,
          'old_books_list':old_books_list,
          'not_available_list':not_available_list
    }
    return render(request, 'filter.html', {'form':form})