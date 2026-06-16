from django.shortcuts import *
from . models import *
from . forms import *

def BookInsert(request):
    if request.method == "POST":
        form = BookForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("allbooks")
    else:
        form = BookForm()
    return render(request, "book_create.html", {'form': form})

def BookEdit(request, pk):
    existing_book = get_object_or_404(book_db, id=pk)
    if request.method == "POST":
        form = BookForm(request.POST, instance=existing_book)
        if form.is_valid():
            form.save()
            return redirect("allbooks") # Fixed name
    else:
        form = BookForm(instance=existing_book)
    return render(request, "book_create.html", {'form': form})
    
def BookDelete(request,pk):
    book=get_object_or_404(book_db,id=pk)
    book.delete()
    return redirect("allbook")
def AllBook(request):
    book=book_db.objects.all()
    return render(request,"allbooks.html",{'book':book})