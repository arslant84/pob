from django import forms
from .models import Person, DailyStatus


class PersonForm(forms.ModelForm):
    class Meta:
        model = Person
        fields = [
            'staff_id', 'name', 'person_type', 'position', 'work_location',
            'home_address', 'work_regime', 'family_status', 'related_staff',
            'date_of_birth', 'address_turkmenistan', 'phone_turkmenistan',
            'address_malaysia', 'phone_malaysia',
            'next_of_kin_name', 'next_of_kin_relationship', 'next_of_kin_address', 'next_of_kin_phone'
        ]
        widgets = {
            'staff_id': forms.TextInput(attrs={'class': 'form-control'}),
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'person_type': forms.Select(attrs={'class': 'form-select'}),
            'position': forms.TextInput(attrs={'class': 'form-control'}),
            'work_location': forms.Select(attrs={'class': 'form-select'}),
            'home_address': forms.TextInput(attrs={'class': 'form-control'}),
            'work_regime': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g., 5/2'}),
            'family_status': forms.Select(attrs={'class': 'form-select'}),
            'related_staff': forms.Select(attrs={'class': 'form-select'}),
            'date_of_birth': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'address_turkmenistan': forms.Textarea(attrs={'class': 'form-control', 'rows': 2}),
            'phone_turkmenistan': forms.TextInput(attrs={'class': 'form-control'}),
            'address_malaysia': forms.Textarea(attrs={'class': 'form-control', 'rows': 2}),
            'phone_malaysia': forms.TextInput(attrs={'class': 'form-control'}),
            'next_of_kin_name': forms.TextInput(attrs={'class': 'form-control'}),
            'next_of_kin_relationship': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'e.g., Spouse, Parent'}),
            'next_of_kin_address': forms.Textarea(attrs={'class': 'form-control', 'rows': 2}),
            'next_of_kin_phone': forms.TextInput(attrs={'class': 'form-control'}),
        }


class DailyStatusForm(forms.ModelForm):
    class Meta:
        model = DailyStatus
        fields = ['person', 'date', 'status', 'remarks']
        widgets = {
            'person': forms.Select(attrs={'class': 'form-select'}),
            'date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'status': forms.Select(attrs={'class': 'form-select'}),
            'remarks': forms.Textarea(attrs={'class': 'form-control', 'rows': 2}),
        }
