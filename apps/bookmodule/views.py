from django.shortcuts import render
from django.http import HttpResponse
from .models import Book
from django.db.models import Q  #option for make search in th db

def index(request):
    name = request.GET.get("name") or "world!"
    return render(request, "bookmodule/index.html" , {"name": name} )
    
def index2(request, val1 = 0):
    return HttpResponse("value1 = "+str(val1))

def viewbook(request, bookId):
    # assume that we have the following books somewhere (e.g. database)
    book1 = {'id':123, 'title':'Continuous Delivery', 'author':'J. Humble and D. Farley'}
    book2 = {'id':456, 'title':'Secrets of Reverse Engineering', 'author':'E. Eilam'}
    targetBook = None
    if book1['id'] == bookId: targetBook = book1
    if book2['id'] == bookId: targetBook = book2
    context = {'book':targetBook} # book is the variable name accessible by the template
    return render(request, 'bookmodule/show.html', context)

def index(request):
    return render(request, "bookmodule/index.html")
def list_books(request):
    return render(request, "bookmodule/list_books.html")
def viewbook(request, bookId):
    return render(request, "bookmodule/one_book.html")
def aboutus(request):
    return render(request, "bookmodule/aboutus.html")
def links(request):
    return render(request, "bookmodule/links.html")
def text_formatting(request):
    return render(request, "bookmodule/text_formatting.html")
def listing(request):
    return render(request, "bookmodule/listing.html")

def tables(request):
    return render(request, "bookmodule/tables.html")

    

def __getBooksList():
    book1 = {'id':12344321, 'title':'Continuous Delivery', 'author':'J.Humble and D. Farley'}
    book2 = {'id':56788765,'title':'Reversing: Secrets of Reverse Engineering', 'author':'E. Eilam'}
    book3 = {'id':43211234, 'title':'The Hundred-Page Machine Learning Book', 'author':'Andriy Burkov'}
    return [book1, book2, book3]

def search(request):
    if request.method == "POST":
        string = request.POST.get('keyword').lower()
        isTitle = request.POST.get('option1')
        isAuthor = request.POST.get('option2')
        # now filter
        books = __getBooksList()
        newBooks = []
        for item in books:
            contained = False
            if isTitle and string in item['title'].lower(): contained = True
            if not contained and isAuthor and string in item['author'].lower(): contained = True
            if contained: newBooks.append(item)
            
        return render(request, 'bookmodule/bookList.html', {'books':newBooks})
    return render(request, "bookmodule/search.html")



#option for make search in th db

#def search(request):
#    if request.method != "POST":
#        return render(request, "bookmodule/search.html")
#
#    keyword = request.POST.get("keyword", "").strip()
#    search_title = request.POST.get("option1")
#    search_author = request.POST.get("option2")
#
#    books = Book.objects.none()
#
#    if keyword and (search_title or search_author):
#        query = Q()
#        if search_title:
#            query |= Q(title__icontains=keyword)
#        if search_author:
#            query |= Q(author__icontains=keyword)
#
#        books = Book.objects.filter(query)
#
#    return render(request, "bookmodule/bookList.html", {"books": books})
#
def simple_query(request):
    mybooks=Book.objects.filter(title__icontains='and') # <- multiple objects
    return render(request, 'bookmodule/bookList.html', {'books':mybooks})

def complex_query(request):
    mybooks=books=Book.objects.filter(author__isnull = False).filter(title__icontains='and').filter(edition__gte = 2).exclude(price__lte = 100)[:10]
    if len(mybooks)>=1:
        return render(request, 'bookmodule/bookList.html', {'books':mybooks})
    else:
        return render(request, 'bookmodule/index.html')
