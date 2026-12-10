from django import forms
from .models import Plant


class PlantForm(forms.ModelForm):

    class Meta:
        model = Plant
        fields = [
            'name',
            'category',
            'price',
            'quantity',
            'description'
        ]

    def clean_quantity(self):
        quantity = self.cleaned_data.get('quantity')

        if quantity is not None and quantity < 0:
            raise forms.ValidationError(
                "Quantity cannot be negative."
            )

        return quantity