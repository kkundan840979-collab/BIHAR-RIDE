
import uuid
from decimal import Decimal

from django.db import models


class ContactEnquiry(models.Model):

    STATUS_CHOICES = [
        ('new', 'New'),
        ('contacted', 'Contacted'),
        ('resolved', 'Resolved'),
    ]

    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone = models.CharField(max_length=15)
    subject = models.CharField(max_length=200)
    message = models.TextField()

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='new'
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Contact Enquiry"
        verbose_name_plural = "Contact Enquiries"
        ordering = ['-created_at']



class CabBooking(models.Model):

    TRIP_CHOICES = [
        ('one_way', 'One Way'),
        ('round_trip', 'Round Trip'),
    ]

    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('confirmed', 'Confirmed'),
        ('completed', 'Completed'),
        ('cancelled', 'Cancelled'),
    ]

    PAYMENT_CHOICES = [
        ('unpaid', 'Unpaid'),
        ('partial', 'Partially Paid'),
        ('paid', 'Paid'),
    ]

    PAYMENT_METHOD_CHOICES = [
        ('cash', 'Cash'),
        ('upi', 'UPI'),
        ('bank_transfer', 'Bank Transfer'),
    ]

    booking_id = models.CharField(
        max_length=20,
        unique=True,
        editable=False
    )

    customer_name = models.CharField(max_length=100)
    mobile_number = models.CharField(max_length=15)

    pickup_location = models.CharField(max_length=200)
    destination = models.CharField(max_length=200)

    pickup_latitude = models.DecimalField(
        max_digits=10, decimal_places=7,
        null=True, blank=True
    )

    pickup_longitude = models.DecimalField(
        max_digits=10, decimal_places=7,
        null=True, blank=True
    )

    destination_latitude = models.DecimalField(
        max_digits=10, decimal_places=7,
        null=True, blank=True
    )

    destination_longitude = models.DecimalField(
        max_digits=10, decimal_places=7,
        null=True, blank=True
    )

    journey_date = models.DateField()
    journey_time = models.TimeField()
    passengers = models.PositiveSmallIntegerField()

    trip_type = models.CharField(
        max_length=20,
        choices=TRIP_CHOICES
    )

    additional_requirements = models.TextField(blank=True)

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='pending'
    )

    confirmed_fare = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        null=True,
        blank=True
    )

    payment_method = models.CharField(
        max_length=20,
        choices=PAYMENT_METHOD_CHOICES,
        default='cash'
    )

    amount_paid = models.DecimalField(
        max_digits=10,
        decimal_places=2,
        default=Decimal('0.00')
    )

    payment_status = models.CharField(
        max_length=20,
        choices=PAYMENT_CHOICES,
        default='unpaid'
    )

    payment_reference = models.CharField(
        max_length=100,
        blank=True
    )

    payment_received_at = models.DateTimeField(
        null=True,
        blank=True
    )

    payment_notes = models.TextField(blank=True)

    payment_verified = models.BooleanField(default=False)

    created_at = models.DateTimeField(auto_now_add=True)

    @property
    def remaining_amount(self):
        fare = self.confirmed_fare or Decimal('0.00')
        paid = self.amount_paid or Decimal('0.00')
        return max(fare - paid, Decimal('0.00'))

    def update_payment_status(self):
        paid = self.amount_paid or Decimal('0.00')
        fare = self.confirmed_fare

        if paid <= 0:
            self.payment_status = 'unpaid'
        elif fare is not None and paid >= fare:
            self.payment_status = 'paid'
        else:
            self.payment_status = 'partial'

    def save(self, *args, **kwargs):
        if not self.booking_id:
            self.booking_id = f"BR-{uuid.uuid4().hex[:10].upper()}"

        if self.amount_paid < 0:
            raise ValueError("Payment cannot be negative.")

        if self.confirmed_fare is not None and self.confirmed_fare < 0:
            raise ValueError("Fare cannot be negative.")

        if self.confirmed_fare is not None and self.amount_paid > self.confirmed_fare:
            raise ValueError("Payment cannot exceed confirmed fare.")

        self.update_payment_status()
        super().save(*args, **kwargs)

    def __str__(self):
        return self.booking_id

    class Meta:
        ordering = ['-created_at']
        verbose_name = "Cab Booking"
        verbose_name_plural = "Cab Bookings"
