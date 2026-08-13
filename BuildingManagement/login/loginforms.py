from django import forms

from .models import Role_Model, Buildermodel, Clientmodel


class Builderform(forms.ModelForm):
    Username = forms.CharField(label='Username', max_length=150)
    Password = forms.CharField(label='Password', widget=forms.PasswordInput)
    ConfirmPassword = forms.CharField(label='Confirm Password', widget=forms.PasswordInput)

    class Meta:
        model = Buildermodel
        fields = ('FirstName', 'LastName', 'Address','State','City','Area','Gender','Website',
                  'MobileNumber', 'Email')

    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get('Password')
        confirm_password = cleaned_data.get('ConfirmPassword')

        if password and confirm_password:
            if password != confirm_password:
                raise forms.ValidationError("Passwords do not match.")

        return cleaned_data




class Clientform(forms.ModelForm):
    Username = forms.CharField(label='Username', max_length=150)
    Password = forms.CharField(label='Password', widget=forms.PasswordInput)
    ConfirmPassword = forms.CharField(label='Confirm Password', widget=forms.PasswordInput)

    class Meta:
        model = Clientmodel
        fields = ('FirstName', 'LastName', 'Address','Gender','State','City','Area',
                  'MobileNumber', 'Email')

    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get('Password')
        confirm_password = cleaned_data.get('ConfirmPassword')

        if password and confirm_password:
            if password != confirm_password:
                raise forms.ValidationError("Passwords do not match.")

        return cleaned_data