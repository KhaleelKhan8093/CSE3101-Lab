from django import forms

from .models import Todo


class TodoForm(forms.ModelForm):
    class Meta:
        model = Todo
        fields = ["title", "description", "completed"]
        widgets = {"description": forms.Textarea(attrs={"rows": 4})}

    # Django strips surrounding whitespace, so a blank title fails "required",
    # and the model's max_length=150 is checked on the server.
    title = forms.CharField(
        max_length=150,
        error_messages={"required": "Please enter a title."},
    )
