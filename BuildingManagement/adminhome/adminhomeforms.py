from django import forms

from .models import Country_model, State_model, City_model, Area_model, Buildingtype_model, Service_model, \
    Facility_model


class Country_form(forms.ModelForm):

    class Meta:
        model=Country_model
        fields=('Country',)

class State_form(forms.ModelForm):

    class Meta:
        model=State_model
        fields=('State','Country')

class City_form(forms.ModelForm):

    class Meta:
        model=City_model
        fields=('City','State')

class Area_form(forms.ModelForm):

    class Meta:
        model=Area_model
        fields=('Area','City')

class Buildingtype_form(forms.ModelForm):
    class Meta:
        model = Buildingtype_model
        fields = ('Buildingtype', 'Description')
        widgets = {
            'Description': forms.Textarea(attrs={
                'rows': 2,      # Number of visible text lines
                'cols': 40,     # Width of the textarea
                'placeholder': 'Enter description here...'  # Optional
            }),
            'Buildingtype': forms.TextInput(attrs={
                'placeholder': 'Enter building type'
            })
        }


class Service_form(forms.ModelForm):

    class Meta:
        model=Service_model
        fields=('Servicetype',)

class Facility_form(forms.ModelForm):

    class Meta:
        model=Facility_model
        fields=('Facility',)






