from django import forms
from django.db.models import CharField, IntegerField

#form definition
# class AddbookForm(forms.Form):
#     title=forms.CharField()
#     author=forms.CharField()
#     price=forms.IntegerField()
#     language=forms.CharField()


#modelform definition
from book.models import Book
class AddbookForm(forms.ModelForm):
    class Meta:
        model=Book
        fields='__all__'