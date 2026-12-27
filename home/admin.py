from django.contrib import admin
from .models import ContactEnquiry, CabBooking


admin.site.site_header = "BIHAR RIDE Administration"
admin.site.site_title = "BIHAR RIDE Admin"
admin.site.index_title = "Booking Management Dashboard"


@admin.register(CabBooking)
class CabBookingAdmin(admin.ModelAdmin):
    list_display = (
        'booking_id',
        'customer_name',
        'mobile_number',
        'pickup_location',
        'destination',
        'journey_date',
        'trip_type',
        'status',
        'confirmed_fare',
        'payment_status',
    )

    list_filter = (
        'status',
        'trip_type',
        'payment_status',
        'journey_date',
    )

    search_fields = (
        'booking_id',
        'customer_name',
        'mobile_number',
        'pickup_location',
        'destination',
    )

    readonly_fields = ('booking_id', 'created_at')
    list_per_page = 20


@admin.register(ContactEnquiry)
class ContactEnquiryAdmin(admin.ModelAdmin):
    list_display = (
        'name',
        'phone',
        'email',
        'subject',
        'status',
        'created_at',
    )

    list_filter = ('status', 'created_at')
    search_fields = ('name', 'phone', 'email', 'subject')
    readonly_fields = ('created_at',)
    list_per_page = 20
