from django import forms
from .models import CabBooking


class CabBookingForm(forms.ModelForm):

    class Meta:
        model = CabBooking

        fields = [
            'customer_name',
            'mobile_number',
            'pickup_location',
            'pickup_latitude',
            'pickup_longitude',
            'destination',
            'destination_latitude',
            'destination_longitude',
            'journey_date',
            'journey_time',
            'passengers',
            'trip_type',
            'payment_method',
            'additional_requirements',
        ]

        widgets = {
            'customer_name': forms.TextInput(attrs={
                'placeholder': 'Enter your full name',
            }),

            'mobile_number': forms.TextInput(attrs={
                'placeholder': 'Enter mobile number',
                'type': 'tel',
            }),

            'pickup_location': forms.TextInput(attrs={
                'placeholder': 'Select pickup location on map',
            }),

            'pickup_latitude': forms.HiddenInput(),
            'pickup_longitude': forms.HiddenInput(),

            'destination': forms.TextInput(attrs={
                'placeholder': 'Select destination on map',
            }),

            'destination_latitude': forms.HiddenInput(),
            'destination_longitude': forms.HiddenInput(),

            'journey_date': forms.DateInput(attrs={
                'type': 'date',
            }),

            'journey_time': forms.TimeInput(attrs={
                'type': 'time',
            }),

            'passengers': forms.NumberInput(attrs={
                'min': 1,
                'max': 5,
            }),

            'payment_method': forms.Select(attrs={
                'class': 'payment-select',
            }),

            'additional_requirements': forms.Textarea(attrs={
                'placeholder': 'Any additional requirements?',
                'rows': 4,
            }),
        }

    def clean_mobile_number(self):
        mobile = self.cleaned_data['mobile_number'].strip()

        if not mobile.isdigit() or len(mobile) != 10:
            raise forms.ValidationError(
                'Please enter a valid 10-digit mobile number.'
            )

        return mobile

    def clean_passengers(self):
        passengers = self.cleaned_data['passengers']

        if passengers < 1 or passengers > 5:
            raise forms.ValidationError(
                'Passenger count must be between 1 and 5.'
            )

        return passengers