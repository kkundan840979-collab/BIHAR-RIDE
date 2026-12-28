
from django.contrib import admin, messages
from django.utils.html import format_html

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
        'amount_paid',
        'remaining_amount_display',
        'payment_method',
        'payment_status_display',
    )

    list_filter = (
        'status',
        'trip_type',
        'payment_method',
        'payment_status',
        'journey_date',
    )

    search_fields = (
        'booking_id',
        'customer_name',
        'mobile_number',
        'pickup_location',
        'destination',
        'payment_reference',
    )

    readonly_fields = (
        'booking_id',
        'created_at',
        'payment_status',
        'remaining_amount_display',
    )

    fieldsets = (
        ('Booking Information', {
            'fields': (
                'booking_id',
                'customer_name',
                'mobile_number',
                'pickup_location',
                'destination',
                'pickup_latitude',
                'pickup_longitude',
                'destination_latitude',
                'destination_longitude',
                'journey_date',
                'journey_time',
                'passengers',
                'trip_type',
                'additional_requirements',
                'status',
                'created_at',
            )
        }),

        ('Fare & Payment Management', {
            'fields': (
                'confirmed_fare',
                'payment_method',
                'amount_paid',
                'remaining_amount_display',
                'payment_status',
                'payment_reference',
                'payment_received_at',
                'payment_notes',
            )
        }),
    )

    list_per_page = 20

    actions = [
        'approve_bookings',
        'reject_bookings',
    ]

    @admin.display(description='Remaining Amount')
    def remaining_amount_display(self, obj):
        return f"₹{obj.remaining_amount:,.2f}"

    @admin.display(description='Payment Status')
    def payment_status_display(self, obj):
        colors = {
            'paid': '#15803d',
            'partial': '#d97706',
            'unpaid': '#dc2626',
        }

        color = colors.get(obj.payment_status, '#64748b')

        return format_html(
            '<strong style="color: {};">{}</strong>',
            color,
            obj.get_payment_status_display()
        )

    @admin.action(description="Approve selected booking requests")
    def approve_bookings(self, request, queryset):
        updated = queryset.filter(status='pending').update(
            status='confirmed'
        )

        self.message_user(
            request,
            f"{updated} booking(s) approved.",
            messages.SUCCESS
        )

    @admin.action(description="Reject selected booking requests")
    def reject_bookings(self, request, queryset):
        updated = queryset.filter(status='pending').update(
            status='cancelled'
        )

        self.message_user(
            request,
            f"{updated} booking(s) rejected.",
            messages.WARNING
        )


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

    list_filter = (
        'status',
        'created_at',
    )

    search_fields = (
        'name',
        'phone',
        'email',
        'subject',
    )

    readonly_fields = ('created_at',)

    list_per_page = 20
