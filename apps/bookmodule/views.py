from django.shortcuts import render, redirect
from django.http import HttpResponse
from .forms import BookForm
from .models import Book, Student, Book2, Publisher
from django.db.models import Count, Sum, Avg, Max, Min, Q, ExpressionWrapper, Value, F, FloatField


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

def lab8_task1(request):
    mybooks=Book.objects.filter(price__lte = 80) # <- multiple objects
    return render(request, 'bookmodule/bookList.html', {'books':mybooks})

def lab8_task2(request):
    mybooks=Book.objects.filter(
    Q(edition__gt = 3) &
    Q(title__icontains='qu')|
    Q(author__icontains='qu')
    )
    if len(mybooks)>=1:
        return render(request, 'bookmodule/bookList.html', {'books':mybooks})
    else:
        return render(request, 'bookmodule/index.html')

def lab8_task3(request):
    mybooks=Book.objects.filter(
    Q(edition__lte = 3) &
    (~Q(title__icontains='qu')|
    ~Q(author__icontains='qu'))
    )
    if len(mybooks)>=1:
        return render(request, 'bookmodule/bookList.html', {'books':mybooks})
    else:
        return render(request, 'bookmodule/index.html')

def lab8_task4(request):
    mybooks=Book.objects.order_by("title")
    return render(request, 'bookmodule/bookList.html', {'books':mybooks})

def lab8_task5(request):

    stats = Book.objects.aggregate(
    book_count=Count("id"),
    total_price=Sum("price"),
    average_price=Avg("price"),
    maximum_price=Max("price"),
    minimum_price=Min("price")
    )
    return render(request, 'bookmodule/lab8_task5.html', {"stats": stats})

def students_per_city(request):
    city_counts = (
       Student.objects
       .values("address__city")
       .annotate(student_count=Count("id"))
       .order_by("address__city")
   )
    return render(request,'bookmodule/students_per_city.html', { "city_counts": city_counts})
                
def lab9_task1(request):
    total = Book2.objects.aggregate(
        total_quantity=Sum("quantity")
    )["total_quantity"] or 0

    books = Book2.objects.all()

    for book in books:
        if total:
            book.availability = book.quantity / total * 100
        else:
            book.availability = 0

    return render(request, 'bookmodule/lab9_task1.html', {"books": books})
    
def lab9_task2(request):
    publishers= Publisher.objects.annotate(
    total_books=Count("book2")
    )
    
    return render(request, 'bookmodule/lab9_task2.html',                  {"publishers": publishers})
    
def lab9_task3(request):
    publishers = Publisher.objects.annotate(
    oldest_pubdate = Min("book2__pubdate"))
    
    return render(request, 'bookmodule/lab9_task3.html', {"publishers" : publishers})

def lab9_task4(request):
    publishers = Publisher.objects.annotate(
     average_price= Avg("book2__price"),
     minimum_price= Min("book2__price"),
     maximum_price= Max("book2__price")
    )
    
    return render(request, 'bookmodule/lab9_task4.html', { "publishers": publishers })

def lab9_task5(request):
    publishers = Publisher.objects.annotate(
    highly_rated_count= Count(
        "book2",filter=Q(book2__rating__gte=4)
        )
    )
    
    return render(request, 'bookmodule/lab9_task5.html', { "publishers": publishers })

def lab9_task6(request):
    publishers = Publisher.objects.annotate(
        matching_books= Count(
        "book2",
        filter=Q(
                 book2__price__gt=50,
                 book2__quantity__lt=5,
                 book2__quantity__gte=1
                 )
            )
    )
    
    return render(request, 'bookmodule/lab9_task6.html', { "publishers": publishers })

def lab10_listbook(request):
    mybooks = Book.objects.all()
    return render(request, 'bookmodule/listBooks_lab10.html', { "books" : mybooks })

def lab10_addbook(request):
    if request.method == "POST":
        Book.objects.create(
        title=request.POST.get("title", "").strip(),
        author=request.POST.get("author", "").strip(),
        price=request.POST.get("price") or 0.0,
        edition=request.POST.get("edition") or 1,
    )
        return redirect("/books/lab9_part1/listbooks")
    return render(request,'bookmodule/addBook_lab10.html')
                
def lab10_editbook(request, bID):
    book = Book.objects.get(id = bID)
    
    if request.method == "POST":
        book.title = request.POST.get("title")
        book.author = request.POST.get("author")
        book.price = request.POST.get("price")
        book.edition = request.POST.get("edition")
        
        book.save()
        return redirect ("/books/lab9_part1/listbooks")
    return render (request,'bookmodule/editBook_lab10.html',{"book": book})

def lab10_deletebook(request, bID):
    book= Book.objects.get(id=bID)
    book.delete()
    
    return redirect("/books/lab9_part1/listbooks")
  
  
def lab10_part2_listbooks(request):
    books = Book.objects.all()
    return render(request, "bookmodule/listBooks_part2.html", {"books": books})
    
def lab10_part2_addbook(request):
    if request.method == "POST":
        form = BookForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("/books/lab9_part2/listbooks")
    else:
        form = BookForm()

    return render(request, "bookmodule/addBook_part2.html", {"form": form})

def lab10_part2_editbook(request, bID):
    book = Book.objects.get(id=bID)

    if request.method == "POST":
        form = BookForm(request.POST, instance=book)
        if form.is_valid():
            form.save()
            return redirect("/books/lab9_part2/listbooks")
    else:
        form = BookForm(instance=book)

    return render(
        request,
        "bookmodule/editBook_part2.html",
        {"form": form, "book": book},
    )

def lab10_part2_deletebook(request, bID):
    obj = Book.objects.get(id=bID)
    obj.delete()
    return redirect("/books/lab9_part2/listbooks")
