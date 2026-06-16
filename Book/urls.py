from django.urls import path
from . import views

# urls.py
urlpatterns = [
    path('bookinsert', views.BookInsert),
    path('allbook', views.AllBook, name="allbooks"),
    # Changed 'id' to 'pk' to match your view function arguments
    path('bookedit/<int:pk>', views.BookEdit, name="bookedit"),
    path('bookdelete/<int:pk>', views.BookDelete, name="bookdelete")
]