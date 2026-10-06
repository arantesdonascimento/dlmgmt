from django import forms
from django.forms import TextInput, Textarea, SelectDateWidget, Select
from .models import Post

from datetime import datetime

#from invoicemanager.models import Customer


class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        #fields = ['client', 'title', 'category', 'content', 'published', 'image']
        #fields = ['task', 'company', 'customer', 'category', 'content', 'published', 'end_time', 'status']
        fields = ['task', 'customer', 'category', 'content', 'published', 'end_time', 'status']
        
        status = forms.ChoiceField(label="",
                                initial='',
                                widget=forms.Select(),
                                required=True)

        widgets = {
        	#'client': TextInput(attrs={'class':'form-control'}),
            #'title': TextInput(attrs={'class':'form-control bg-warning'}),
            'task': Select(attrs={'class':'form-control'}),
            #'company': Select(attrs={'class':'form-control'}),
            'customer': Select(attrs={'class':'form-control'}),
            'category': Select(attrs={'class':'form-control'}),
            #'published': SelectDateWidget(attrs={'class':'form-control'}),
            #'published': SelectDateWidget(attrs={'class':'form-control'}, years=range(2018, 2020)),
            'published': SelectDateWidget(attrs={'class':'form-control'},years=range(datetime.now().year - 6, datetime.now().year + 1)),
            'end_time': SelectDateWidget(attrs={'class':'form-control'}),
            'content': Textarea(attrs={'class':'form-control','rows': 3, }),

        }
