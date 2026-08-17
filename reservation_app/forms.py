from django import forms
from .models import Customer, TableCategory, Table, ReservationStatus, Reservation, Payment

# AuditLog does not require a public form because audit records should normally be created programmatically[cite: 1].

class CustomerForm(forms.ModelForm):
    class Meta:
        model = Customer
        fields = ['first_name', 'last_name', 'email', 'phone']
        # System-generated fields such as IDs and timestamps are excluded[cite: 1].

class TableCategoryForm(forms.ModelForm):
    class Meta:
        model = TableCategory
        fields = ['name', 'description']

class TableForm(forms.ModelForm):
    class Meta:
        model = Table
        fields = ['table_number', 'category', 'capacity', 'location', 'is_active']

class ReservationStatusForm(forms.ModelForm):
    class Meta:
        model = ReservationStatus
        fields = ['name', 'description', 'is_active']

class PaymentForm(forms.ModelForm):
    class Meta:
        model = Payment
        fields = ['reservation', 'amount', 'payment_method', 'payment_status', 'paid_at', 'transaction_id']
        widgets = {
            'paid_at': forms.DateTimeInput(attrs={'type': 'datetime-local'}),
        }

class ReservationForm(forms.ModelForm):
    class Meta:
        model = Reservation
        fields = ['customer', 'table', 'status', 'reservation_date', 'start_time', 'end_time', 'guests', 'notes']
        # Adding appropriate widgets for reservation date, start time, end time, and numeric inputs[cite: 1].
        widgets = {
            'reservation_date': forms.DateInput(attrs={'type': 'date'}),
            'start_time': forms.TimeInput(attrs={'type': 'time'}),
            'end_time': forms.TimeInput(attrs={'type': 'time'}),
            'guests': forms.NumberInput(attrs={'min': 1}),
        }

    # Implement form validation[cite: 1].
    def clean_guests(self):
        guests = self.cleaned_data.get('guests')
        # Validate that the number of guests is positive[cite: 1].
        if guests is not None and guests <= 0:
            raise forms.ValidationError("Number of guests must be a positive number.")
        return guests

    def clean(self):
        cleaned_data = super().clean()
        start_time = cleaned_data.get('start_time')
        end_time = cleaned_data.get('end_time')
        guests = cleaned_data.get('guests')
        table = cleaned_data.get('table')

        # Validate that the reservation end time is later than the start time[cite: 1].
        if start_time and end_time and end_time <= start_time:
            raise forms.ValidationError("Reservation end time must be later than the start time.")

        # Validate that a selected table can accommodate the specified number of guests[cite: 1].
        if guests and table and guests > table.capacity:
            raise forms.ValidationError(f"This table can only accommodate up to {table.capacity} guests.")

        return cleaned_data