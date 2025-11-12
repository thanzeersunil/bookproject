from django.urls import path
from .import views


urlpatterns = [
    path("createbook/",views.createBook,name='createbook'),

    path("author/",views.Create_Author,name='author'),

    path("",views.listBook,name='booklist'),

    path("detailview/<int:book_id>/",views.detailsView,name='details'),

    path("updateview/<int:book_id>/",views.updateBook,name='update'),

    path("deleteview/<int:book_id>/",views.deleteview,name='delete'),

    path("index/",views.index),

    path("search/",views.search_book,name='search')
] 
