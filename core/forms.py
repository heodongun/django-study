from django import forms

from .models import StudyNote


class StudyNoteForm(forms.ModelForm):
    class Meta:
        model = StudyNote
        fields = ("title", "level", "body")
        widgets = {
            "body": forms.Textarea(attrs={"rows": 6, "placeholder": "배운 내용을 자유롭게 메모해보세요."})
        }
