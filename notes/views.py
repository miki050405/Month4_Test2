from django.shortcuts import render
from django.contrib.auth.mixins import LoginRequiredMixin
from django.shortcuts import redirect, render
from django.urls import reverse_lazy
from django.views.generic import CreateView, DetailView, ListView, UpdateView, DeleteView
from notes.form import NoteForm, CategoryForm
from notes.models import Category, Note
from typing import Any
from django.db.models.query import QuerySet
# Create your views here.
def home(request):
    return render(request, "base.html")

def get_categories():
    return Category.objects.all()

class NoteListView(ListView):
    template_name = "notes/notes.html"
    model = Note
    context_object_name = "notes"

    def get_context_data(self, **kwargs: Any) -> dict[str, Any]:
        context = super().get_context_data(**kwargs)
        context["categories"] = get_categories()
        return context

    def get_queryset(self):
        return Note.objects.filter(user=self.request.user).order_by("-is_pinned", "-created_at")


class NoteDetailView(DetailView):
    template_name = "notes/note.html"
    model = Note
    context_object_name = "note"

class NoteCreateView(LoginRequiredMixin, CreateView):
    model = Note
    template_name = "notes/create_note.html"
    form_class = NoteForm
    success_url = reverse_lazy("notes")

    def get_context_data(self, **kwargs: Any) -> dict[str, Any]:
        context = super().get_context_data(**kwargs)
        context["categories"] = get_categories()
        return context
    
    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)
    
class NoteUpdateView(LoginRequiredMixin, UpdateView):
    model = Note
    template_name = "notes/update_note.html"
    form_class = NoteForm
    success_url = reverse_lazy("notes")
    def get_queryset(self):
        return Note.objects.filter(user=self.request.user)

class NoteDeleteView(LoginRequiredMixin, DeleteView):
    model = Note
    template_name = "notes/delete_note.html"
    success_url = reverse_lazy("notes")

class CategoryCreateView(LoginRequiredMixin, CreateView):
    model = Category
    template_name = "categories/create_category.html"
    form_class = CategoryForm
    success_url = reverse_lazy("notes")
    
    def form_valid(self, form):
        form.instance.user = self.request.user
        return super().form_valid(form)

def get_notes_by_category(request, id):
    category = Category.objects.filter(id=id).first()
    if not category:
        return redirect("notes")
    notes = category.notes.filter(user=request.user).order_by( "-is_pinned","-created_at")
    categories = Category.objects.all()
    return render(
        request,
        template_name="notes/notes.html",
        context={"notes": notes, "category": category,"categories": categories},
    )
