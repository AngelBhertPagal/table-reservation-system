from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from .models import Customer, TableCategory, Table, ReservationStatus, Reservation, Payment, AuditLog
from .forms import CustomerForm, TableCategoryForm, TableForm, ReservationStatusForm, ReservationForm, PaymentForm

# ==========================================
# CUSTOMER VIEWS
# ==========================================
# Implements customer list, detail, create, update, and delete views[cite: 1].
class CustomerListView(ListView):
    model = Customer

class CustomerDetailView(DetailView):
    model = Customer

class CustomerCreateView(CreateView):
    model = Customer
    form_class = CustomerForm
    success_url = reverse_lazy('reservation_app:customer_list')

class CustomerUpdateView(UpdateView):
    model = Customer
    form_class = CustomerForm
    success_url = reverse_lazy('reservation_app:customer_list')

class CustomerDeleteView(DeleteView):
    model = Customer
    success_url = reverse_lazy('reservation_app:customer_list')

# ==========================================
# TABLE CATEGORY VIEWS
# ==========================================
# Implements table category list, detail, create, update, and delete views[cite: 1].
class TableCategoryListView(ListView):
    model = TableCategory

class TableCategoryDetailView(DetailView):
    model = TableCategory

class TableCategoryCreateView(CreateView):
    model = TableCategory
    form_class = TableCategoryForm
    success_url = reverse_lazy('reservation_app:tablecategory_list')

class TableCategoryUpdateView(UpdateView):
    model = TableCategory
    form_class = TableCategoryForm
    success_url = reverse_lazy('reservation_app:tablecategory_list')

class TableCategoryDeleteView(DeleteView):
    model = TableCategory
    success_url = reverse_lazy('reservation_app:tablecategory_list')

# ==========================================
# TABLE VIEWS
# ==========================================
# Implements table list, detail, create, update, and delete views[cite: 1].
class TableListView(ListView):
    model = Table

class TableDetailView(DetailView):
    model = Table

class TableCreateView(CreateView):
    model = Table
    form_class = TableForm
    success_url = reverse_lazy('reservation_app:table_list')

class TableUpdateView(UpdateView):
    model = Table
    form_class = TableForm
    success_url = reverse_lazy('reservation_app:table_list')

class TableDeleteView(DeleteView):
    model = Table
    success_url = reverse_lazy('reservation_app:table_list')

# ==========================================
# RESERVATION STATUS VIEWS
# ==========================================
# Implements reservation status list, create, update, and delete views[cite: 1].
class ReservationStatusListView(ListView):
    model = ReservationStatus

class ReservationStatusCreateView(CreateView):
    model = ReservationStatus
    form_class = ReservationStatusForm
    success_url = reverse_lazy('reservation_app:reservationstatus_list')

class ReservationStatusUpdateView(UpdateView):
    model = ReservationStatus
    form_class = ReservationStatusForm
    success_url = reverse_lazy('reservation_app:reservationstatus_list')

class ReservationStatusDeleteView(DeleteView):
    model = ReservationStatus
    success_url = reverse_lazy('reservation_app:reservationstatus_list')

# ==========================================
# RESERVATION VIEWS
# ==========================================
# Implements reservation list, detail, create, update, and delete/cancel views[cite: 1].
class ReservationListView(ListView):
    model = Reservation

    def get_queryset(self):
        queryset = super().get_queryset()
        # Provide filtering or retrieval of reservations by customer[cite: 1].
        customer_id = self.request.GET.get('customer')
        # Provide filtering or retrieval of reservations by reservation date[cite: 1].
        res_date = self.request.GET.get('date')
        
        if customer_id:
            queryset = queryset.filter(customer_id=customer_id)
        if res_date:
            queryset = queryset.filter(reservation_date=res_date)
            
        return queryset

class ReservationDetailView(DetailView):
    model = Reservation

class ReservationCreateView(CreateView):
    model = Reservation
    form_class = ReservationForm
    success_url = reverse_lazy('reservation_app:reservation_list')

    # Create an audit record when important reservation actions occur[cite: 1].
    def form_valid(self, form):
        response = super().form_valid(form)
        AuditLog.objects.create(
            reservation=self.object,
            action="Reservation Created",
            performed_by="System User"
        )
        return response

class ReservationUpdateView(UpdateView):
    model = Reservation
    form_class = ReservationForm
    success_url = reverse_lazy('reservation_app:reservation_list')

    # Create an audit record when important reservation actions occur[cite: 1].
    def form_valid(self, form):
        response = super().form_valid(form)
        AuditLog.objects.create(
            reservation=self.object,
            action="Reservation Updated",
            performed_by="System User"
        )
        return response

class ReservationDeleteView(DeleteView):
    model = Reservation
    success_url = reverse_lazy('reservation_app:reservation_list')

    # Create an audit record when important reservation actions occur[cite: 1].
    def form_valid(self, form):
        AuditLog.objects.create(
            reservation=self.object,
            action="Reservation Cancelled/Deleted",
            performed_by="System User"
        )
        return super().form_valid(form)

# ==========================================
# PAYMENT VIEWS
# ==========================================
# Implements payment list, detail, create, and update views[cite: 1].
class PaymentListView(ListView):
    model = Payment

    def get_queryset(self):
        queryset = super().get_queryset()
        # Support retrieving payments associated with a reservation[cite: 1].
        reservation_id = self.request.GET.get('reservation')
        
        if reservation_id:
            queryset = queryset.filter(reservation_id=reservation_id)
            
        return queryset

class PaymentDetailView(DetailView):
    model = Payment

class PaymentCreateView(CreateView):
    model = Payment
    form_class = PaymentForm
    success_url = reverse_lazy('reservation_app:payment_list')

class PaymentUpdateView(UpdateView):
    model = Payment
    form_class = PaymentForm
    success_url = reverse_lazy('reservation_app:payment_list')

# ==========================================
# AUDIT LOG VIEWS
# ==========================================
# Implements audit log list and detail views[cite: 1].
class AuditLogListView(ListView):
    model = AuditLog

    def get_queryset(self):
        queryset = super().get_queryset()
        # Allow audit logs to be filtered by reservation[cite: 1].
        reservation_id = self.request.GET.get('reservation')
        
        if reservation_id:
            queryset = queryset.filter(reservation_id=reservation_id)
            
        return queryset

class AuditLogDetailView(DetailView):
    model = AuditLog
