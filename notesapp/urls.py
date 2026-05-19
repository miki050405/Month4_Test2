"""
URL configuration for notesapp project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from notes.views import (
    home,
    NoteListView,
    NoteDetailView,
    NoteCreateView,
    NoteUpdateView,
    NoteDeleteView,
    CategoryCreateView,
    get_notes_by_category,
)
from users.views import CreateUserView, login_user, logout_user
urlpatterns = [
    path('admin/', admin.site.urls),
    path("", home, name="home"),
    path("user/login/", login_user, name="login"),
    path("user/logout/", logout_user, name="logout"),
    path("user/register/", CreateUserView.as_view(), name="register"),
    path("notes/", NoteListView.as_view(), name="notes"),
    path("notes/<int:pk>/", NoteDetailView.as_view(), name="note"),
    path("notes/create", NoteCreateView.as_view(), name="create_note"),
    path("notes/<int:pk>/update/", NoteUpdateView.as_view(), name="update_note"),
    path("notes/<int:pk>/delete/", NoteDeleteView.as_view(), name="delete_note"),
    path("categories/create", CategoryCreateView.as_view(), name="create_category"),
    path("notes/category/<int:id>/", get_notes_by_category, name="notes_by_category"),
]
