from django import forms

from .models import Building_model, Occup_Shop_dt, ServiceProvider, Advertise, Committee


class Building_forms(forms.ModelForm):
    Building_address = forms.CharField(
        widget=forms.Textarea(attrs={'rows': 3, 'cols': 25, 'class': 'form-control', 'maxlength': 255}),
    )
    Description = forms.CharField(
        widget=forms.Textarea(attrs={'rows': 3, 'cols': 25, 'class': 'form-control', 'maxlength': 255}),
    )
    class Meta:
        model=Building_model
        fields=('Building_name','Building_address','Number_of_floors','Number_of_shop','Society_name','Contact_number','Website',
                'Email','Establish_year','Building_type','Area','Description','Is_lift','Is_firesafety','Image','Image1','Image2')


class OccupShopForm(forms.ModelForm):
    class Meta:
        model = Occup_Shop_dt
        # Shop_no is auto-generated, so it's not exposed on the form
        fields = [
            'Building','Floor_no','Shop_holder_name', 'Shop_business', 'Holder_contactno',
            'Shopowner_name', 'Owner_contactno', 'Shop_area', 'Carpet_area', 'Is_rent',
            'Average_rent', 'facilities'
        ]
        widgets = {
            'Building': forms.Select(attrs={'class': 'form-select'}),
            'Floor_no': forms.NumberInput(attrs={'class': 'form-control', 'min': 0}),
            'Shop_holder_name': forms.TextInput(attrs={'class': 'form-control', 'maxlength': 50}),
            'Shop_business': forms.TextInput(attrs={'class': 'form-control', 'maxlength': 50}),
            'Holder_contactno': forms.TextInput(attrs={'class': 'form-control', 'maxlength': 15}),
            'Shopowner_name': forms.TextInput(attrs={'class': 'form-control', 'maxlength': 50}),
            'Owner_contactno': forms.TextInput(attrs={'class': 'form-control', 'maxlength': 15}),
            'Shop_area': forms.TextInput(attrs={'class': 'form-control', 'maxlength': 25}),
            'Carpet_area': forms.NumberInput(attrs={'class': 'form-control', 'maxlength': 25}),
            'Is_rent': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
            'Average_rent': forms.NumberInput(attrs={'class': 'form-control', 'min': 0}),
            'facilities': forms.SelectMultiple(attrs={'class': 'form-select', 'size': 6}),

        }

    def clean_Holder_contactno(self):
        val = self.cleaned_data.get('Holder_contactno', '') or ''
        digits = ''.join(ch for ch in val if ch.isdigit())
        if not digits:
            raise forms.ValidationError('Holder contact number must contain digits')
        if len(digits) < 7 or len(digits) > 15:
            raise forms.ValidationError('Holder contact number must be between 7 and 15 digits')
        return val

    def clean_Owner_contactno(self):
        val = self.cleaned_data.get('Owner_contactno', '') or ''
        digits = ''.join(ch for ch in val if ch.isdigit())
        if not digits:
            raise forms.ValidationError('Owner contact number must contain digits')
        if len(digits) < 7 or len(digits) > 15:
            raise forms.ValidationError('Owner contact number must be between 7 and 15 digits')
        return val

    def clean(self):
        cleaned = super().clean()
        is_rent = cleaned.get('Is_rent')
        avg = cleaned.get('Average_rent')
        floor_no = cleaned.get('Floor_no')

        # Average rent required if rented
        if is_rent:
            if avg is None or avg <= 0:
                self.add_error('Average_rent', 'Average rent must be a positive number when the shop is for rent')

        # Floor number non-negative
        if floor_no is not None and floor_no < 0:
            self.add_error('Floor_no', 'Floor number cannot be negative')

        return cleaned


class ServiceProviderForm(forms.ModelForm):
    class Meta:
        model = ServiceProvider
        fields = [
            'Servprov_name', 'Contact_person', 'Contact_no',
            'NoOf_person', 'Monthly_amount', 'Account_no', 'Bank_name',
            'Servicetype', 'Building', 'Description'
        ]
        widgets = {
            'Servprov_name': forms.TextInput(attrs={'class': 'form-control', 'maxlength': 30, 'placeholder': 'Service Provider Name'}),
            'Contact_person': forms.TextInput(attrs={'class': 'form-control', 'maxlength': 20, 'placeholder': 'Contact Person Name'}),
            'Contact_no': forms.TextInput(attrs={'class': 'form-control', 'maxlength': 15, 'placeholder': 'Contact Number'}),

            'NoOf_person': forms.NumberInput(attrs={'class': 'form-control', 'min': 1, 'placeholder': 'Number of Person'}),
            'Monthly_amount': forms.NumberInput(attrs={'class': 'form-control', 'min': 0, 'placeholder': 'Monthly Amount'}),
            'Account_no': forms.TextInput(attrs={'class': 'form-control', 'maxlength': 30, 'placeholder': 'Account Number'}),
            'Bank_name': forms.TextInput(attrs={'class': 'form-control', 'maxlength': 50, 'placeholder': 'Bank Name'}),
            'Servicetype': forms.Select(attrs={'class': 'form-select'}),
            'Building': forms.Select(attrs={'class': 'form-select'}),
            'Description': forms.Textarea(attrs={'class': 'form-control', 'maxlength': 500, 'rows': 3, 'placeholder': 'Description'}),
        }

    def clean_Contact_no(self):
        val = self.cleaned_data.get('Contact_no', '') or ''
        digits = ''.join(ch for ch in val if ch.isdigit())
        if not digits:
            raise forms.ValidationError('Contact number must contain digits')
        if len(digits) < 7 or len(digits) > 15:
            raise forms.ValidationError('Contact number must be between 7 and 15 digits')
        return val



    def clean(self):
        cleaned = super().clean()
        nop = cleaned.get('NoOf_person')
        amount = cleaned.get('Monthly_amount')

        if nop is not None and nop <= 0:
            self.add_error('NoOf_person', 'Number of persons must be at least 1')

        if amount is not None and amount < 0:
            self.add_error('Monthly_amount', 'Monthly amount cannot be negative')

        return cleaned


# Advertise form
class AdvertiseForm(forms.ModelForm):
    class Meta:
        model = Advertise  # placeholder filled below with import-time binding
        fields = ['Advertise_name', 'Advertise_description', 'Start_date', 'End_date', 'Image1', 'Shop', 'Building']
        widgets = {
            'Advertise_name': forms.TextInput(attrs={'class': 'form-control', 'maxlength': 30}),
            'Advertise_description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'maxlength': 255}),
            'Start_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'End_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'Is_paid': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
            'Is_active': forms.CheckboxInput(attrs={'class': 'form-check-input'}),
            'Shop': forms.Select(attrs={'class': 'form-select'}),
            'Building': forms.Select(attrs={'class': 'form-select'}),
        }

    def __init__(self, *args, **kwargs):
        # Bind the model at runtime to avoid circular import ordering issues
        from .models import Advertise
        self._meta.model = Advertise
        super().__init__(*args, **kwargs)

    def clean(self):
        cleaned = super().clean()
        start = cleaned.get('Start_date')
        end = cleaned.get('End_date')
        if start and end and end <= start:
            self.add_error('End_date', 'End date must be after start date')
        return cleaned

# Committee form
class CommitteeForm(forms.ModelForm):
    class Meta:
        model = Committee
        fields = [
            'Committee_name', 'President', 'Vice_president', 'Secretary',
            'Joint_secretary', 'Treasurer', 'Director1', 'Director2',
            'Director3', 'Director4', 'Director5', 'Building'
        ]
        widgets = {
            'Committee_name': forms.TextInput(attrs={'class': 'form-control', 'maxlength': 20, 'placeholder': 'Committee Name'}),
            'President': forms.TextInput(attrs={'class': 'form-control', 'maxlength': 20, 'placeholder': 'President Name'}),
            'Vice_president': forms.TextInput(attrs={'class': 'form-control', 'maxlength': 20, 'placeholder': 'Vice President Name'}),
            'Secretary': forms.TextInput(attrs={'class': 'form-control', 'maxlength': 20, 'placeholder': 'Secretary Name'}),
            'Joint_secretary': forms.TextInput(attrs={'class': 'form-control', 'maxlength': 20, 'placeholder': 'Joint Secretary Name'}),
            'Treasurer': forms.TextInput(attrs={'class': 'form-control', 'maxlength': 20, 'placeholder': 'Treasurer Name'}),
            'Director1': forms.TextInput(attrs={'class': 'form-control', 'maxlength': 20, 'placeholder': 'Director 1 Name'}),
            'Director2': forms.TextInput(attrs={'class': 'form-control', 'maxlength': 20, 'placeholder': 'Director 2 Name'}),
            'Director3': forms.TextInput(attrs={'class': 'form-control', 'maxlength': 20, 'placeholder': 'Director 3 Name'}),
            'Director4': forms.TextInput(attrs={'class': 'form-control', 'maxlength': 20, 'placeholder': 'Director 4 Name'}),
            'Director5': forms.TextInput(attrs={'class': 'form-control', 'maxlength': 20, 'placeholder': 'Director 5 Name'}),
            'Building': forms.Select(attrs={'class': 'form-select'}),
        }

    def clean(self):
        cleaned = super().clean()
        # Validate that all names are provided
        required_fields = [
            'Committee_name', 'President', 'Vice_president', 'Secretary',
            'Joint_secretary', 'Treasurer', 'Director1', 'Director2',
            'Director3', 'Director4', 'Director5'
        ]
        for field_name in required_fields:
            value = cleaned.get(field_name, '').strip()
            if not value:
                self.add_error(field_name, 'This field is required.')
        return cleaned


