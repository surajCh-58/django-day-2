from django import forms
from .models import *

class BookForm(forms.ModelForm):
    class Meta:
        model = book_db
        fields=['title','author','published_year','isbn']
        labels={
            'title':'Book Title',
            'author':'Book Author',
            'published_year':'Published_year',
            'isbn':'ISBN'
        }
    def __init__(self,*args,**kwargs):
        super().__init__(*args,**kwargs)
        common_class=("")
        for label,input_field in self.fields.items():
                input_field.widget.attrs.update({'class':common_class})
                if label=="title":input_field.widget.attrs.update({'placeholder':'Enter a title'})
                if label=="author":input_field.widget.attrs.update({'placeholder':'Enter  author'})
                if label=="published_year":input_field.widget.attrs.update({'placeholder':'yyyy-mm-dd','type':'date'})
                if label=="isbn":input_field.widget.attrs.update({'placeholder':'Enter isbn'})