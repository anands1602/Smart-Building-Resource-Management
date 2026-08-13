from django import forms
from .models import ShopBooking, ComplaintModel
from datetime import date


class ShopBookingForm(forms.ModelForm):
    """Form for users to book a shop"""

    class Meta:
        model = ShopBooking
        fields = [
            'Full_name',
            'Email',
            'Contact_no',
            'Company_name',
            'Business_type',
            'Expected_start_date',
            'Expected_end_date',
            'Number_of_employees',
            'Message',
        ]
        widgets = {
            'Full_name': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Enter your full name',
                    'required': True,
                }
            ),
            'Email': forms.EmailInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Enter your email address',
                    'required': True,
                }
            ),
            'Contact_no': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Enter your contact number',
                    'maxlength': '15',
                    'required': True,
                }
            ),
            'Company_name': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Enter your company name (optional)',
                }
            ),
            'Business_type': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Enter type of business (e.g., Retail, Food, Services)',
                    'required': True,
                }
            ),
            'Expected_start_date': forms.DateInput(
                attrs={
                    'class': 'form-control',
                    'type': 'date',
                    'min': date.today().isoformat(),
                    'required': True,
                }
            ),
            'Expected_end_date': forms.DateInput(
                attrs={
                    'class': 'form-control',
                    'type': 'date',
                    'min': date.today().isoformat(),
                }
            ),
            'Number_of_employees': forms.NumberInput(
                attrs={
                    'class': 'form-control',
                    'min': '1',
                    'value': '1',
                    'required': True,
                }
            ),
            'Message': forms.Textarea(
                attrs={
                    'class': 'form-control',
                    'placeholder': 'Any additional message or requirements (optional)',
                    'rows': 4,
                }
            ),
        }

    def clean(self):
        cleaned_data = super().clean()
        start_date = cleaned_data.get('Expected_start_date')
        end_date = cleaned_data.get('Expected_end_date')

        # Validate that start date is not in the past
        if start_date and start_date < date.today():
            self.add_error('Expected_start_date', 'Start date cannot be in the past.')

        # Validate that end date is after start date if provided
        if start_date and end_date and end_date < start_date:
            self.add_error('Expected_end_date', 'End date must be after start date.')

        return cleaned_data


class ComplaintForm(forms.ModelForm):
    """Form for users to add complaints"""

    class Meta:
        model = ComplaintModel
        fields = ['Email', 'Complaints', 'Shop']
        widgets = {
            'Email': forms.EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter your email address'
            }),
            'Complaints': forms.Textarea(attrs={
                'class': 'form-control',
                'placeholder': 'Describe your complaint in detail',
                'rows': 4
            }),
            'Shop': forms.Select(attrs={'class': 'form-select'}),
        }

    def __init__(self, *args, user=None, **kwargs):
        super().__init__(*args, **kwargs)
        # Filter shops based on user's approved bookings
        if user:
            from login.models import Clientmodel
            try:
                client = Clientmodel.objects.get(Login=user)
                # Get shops where user has approved bookings
                booked_shops = ShopBooking.objects.filter(
                    User=client,
                    Status='approved'
                ).values_list('Shop_id', flat=True)
                # Filter shop queryset
                from shopadmin.models import Occup_Shop_dt
                self.fields['Shop'].queryset = Occup_Shop_dt.objects.filter(id__in=booked_shops)
            except:
                # If something goes wrong, show all shops
                from shopadmin.models import Occup_Shop_dt
                self.fields['Shop'].queryset = Occup_Shop_dt.objects.all()

