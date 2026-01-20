from django import forms
from .models import Route, Airport

class RouteForm(forms.ModelForm):
    class Meta:
        model = Route
        fields = ['source', 'destination', 'position', 'duration', 'distance']
        widgets = {
            'source': forms.Select(attrs={'class': 'form-select'}),
            'destination': forms.Select(attrs={'class': 'form-select'}),
            'position': forms.Select(attrs={'class': 'form-select'}),
            'duration': forms.NumberInput(attrs={'class': 'form-input', 'placeholder': 'Duration (min)'}),
            'distance': forms.NumberInput(attrs={'class': 'form-input', 'placeholder': 'Distance (km)'}),
        }

class SearchQ1Form(forms.Form):
    start_airport = forms.ModelChoiceField(queryset=Airport.objects.all(), widget=forms.Select(attrs={'class': 'form-select'}))
    n = forms.IntegerField(min_value=1, label="N (Steps)", widget=forms.NumberInput(attrs={'class': 'form-input'}))
    position = forms.ChoiceField(choices=Route.POSITION_CHOICES, widget=forms.Select(attrs={'class': 'form-select'}))

class SearchQ2Form(forms.Form):
    start_airport = forms.ModelChoiceField(queryset=Airport.objects.all(), label="Start Airport", widget=forms.Select(attrs={'class': 'form-select'}))

class SearchQ3Form(forms.Form):
    start_airport = forms.ModelChoiceField(queryset=Airport.objects.all(), label="Start", widget=forms.Select(attrs={'class': 'form-select'}))
    end_airport = forms.ModelChoiceField(queryset=Airport.objects.all(), label="End", widget=forms.Select(attrs={'class': 'form-select'}))
