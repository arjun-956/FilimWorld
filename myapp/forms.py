from django import forms


class CastForm(forms.Form):

    cast=forms.CharField(widget=forms.TextInput(attrs={"class":"form-control mb-3"}))
    actor=forms.CharField(widget=forms.TextInput(attrs={"class":"form-control mb-3"}))
    acterss=forms.CharField(widget=forms.TextInput(attrs={"class":"form-control mb-3"}))
    num_actors=forms.IntegerField(widget=forms.NumberInput(attrs={"class":"form-control mb-3"}))
    musician=forms.CharField(widget=forms.TextInput(attrs={"class":"form-control mb-3"}))

    
