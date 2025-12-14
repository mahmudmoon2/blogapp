from django import forms
from .models import Blog

class blogForm(forms.ModelForm):
    class Meta:
        model = Blog
        fields = ["title" , "content"]
        widgets = {
            'title' : forms.TextInput (
                attrs={
                    "class" : "w-full p-2 border rounded" , 
                    "placeholder" : "Write your blog Title" ,
                 }
                ),
            'content' : forms.Textarea (
                attrs={
                    "class" : "w-full p-2 border rounded" , "rows": 5 ,
                    "placeholder" : "Write full blog here" ,
                 }
                ),
            }