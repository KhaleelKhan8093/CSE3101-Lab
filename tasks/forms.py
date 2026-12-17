from django import forms
from .models import Todo


class TodoForm(forms.ModelForm):
    # Django already rejects a blank title (or only spaces)
    # and titles longer than 150 characters
    class Meta:
        model = Todo
        fields = ['title', 'description', 'completed']
