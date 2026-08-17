from django.db import models

class Customer(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField(unique=True) # Unique constraint required by ERD
    phone = models.CharField(max_length=20, unique=True) # Unique constraint required by ERD
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"

class TableCategory(models.Model):
    name = models.CharField(max_length=100, unique=True) # Unique constraint required by ERD
    description = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name

class Table(models.Model):
    table_number = models.CharField(max_length=20, unique=True) # Unique constraint required by ERD
    category = models.ForeignKey(TableCategory, on_delete=models.CASCADE, related_name='tables') # A table can be assigned to a table category
    capacity = models.PositiveIntegerField()
    location = models.CharField(max_length=100)
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Table {self.table_number} ({self.capacity} Guests)"

class ReservationStatus(models.Model):
    name = models.CharField(max_length=50, unique=True)
    description = models.TextField()
    is_active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name

class Reservation(models.Model):
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE, related_name='reservations')
    table = models.ForeignKey(Table, on_delete=models.CASCADE, related_name='reservations')
    # The ERD notes specify that Reservation Status is a lookup for consistent values
    status = models.ForeignKey(ReservationStatus, on_delete=models.PROTECT, related_name='reservations')
    reservation_date = models.DateField()
    start_time = models.TimeField()
    end_time = models.TimeField()
    guests = models.PositiveIntegerField()
    notes = models.TextField(null=True, blank=True) # ERD specifies (Null)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Reservation {self.id} - {self.customer}"

class Payment(models.Model):
    # The ERD notes state "A Reservation can have one Payment"
    reservation = models.OneToOneField(Reservation, on_delete=models.CASCADE, related_name='payment')
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    payment_method = models.CharField(max_length=50)
    payment_status = models.CharField(max_length=50)
    paid_at = models.DateTimeField(null=True, blank=True) # ERD specifies (Null)
    transaction_id = models.CharField(max_length=100, unique=True, null=True, blank=True) # ERD specifies (Unique, Null)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Payment {self.id} for Reservation {self.reservation_id}"

class AuditLog(models.Model):
    reservation = models.ForeignKey(Reservation, on_delete=models.CASCADE, related_name='audit_logs')
    action = models.CharField(max_length=255)
    performed_by = models.CharField(max_length=100)
    action_time = models.DateTimeField(auto_now_add=True)
    details = models.TextField(null=True, blank=True) # ERD specifies (Null)

    def __str__(self):
        return f"Audit {self.id} - {self.action}"
