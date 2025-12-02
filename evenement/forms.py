from django import forms
from .models import Evenement

class EvenementForm(forms.ModelForm):
    date = forms.DateField(widget=forms.DateInput(attrs={'type':'date'}))
    heure = forms.TimeField(widget=forms.TimeInput(attrs={'type':'time'}), required=False)
    class Meta:
        model = Evenement
        fields = ['titre','description','date','heure','lieu', 'categorie','capacite','image']
        

