from django.forms import ModelForm
from notes.models import Category, Note
class NoteForm(ModelForm):
    class Meta:
        model = Note
        fields = ["title", "content", "category", "is_pinned"]

class CategoryForm(ModelForm):
    class Meta:
        model = Category
        fields = ['name']