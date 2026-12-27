from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import ContactEnquiry, CabBooking
from .forms import CabBookingForm


def index(request):
    return render(request, 'index.html')


def about(request):
    return render(request, 'about.html')


def services(request):
    return render(request, 'services.html')


def contact(request):
    if request.method == 'POST':
        name = request.POST.get('name', '')
        email = request.POST.get('email', '')
        phone = request.POST.get('phone', '')
        subject = request.POST.get('subject', '')
        message = request.POST.get('message', '')

        if not all([name, email, phone, subject, message]):
            messages.error(request, 'Please fill in all fields.')
        else:
            ContactEnquiry.objects.create(
                name=name,
                email=email,
                phone=phone,
                subject=subject,
                message=message
            )
            messages.success(request, 'Enquiry submitted successfully!')
            return redirect('contact')

    return render(request, 'contact.html')


def book_cab(request):
    if request.method == 'POST':
        form = CabBookingForm(request.POST)

        if form.is_valid():
            booking = form.save()
            return redirect(
                'booking_confirmation',
                booking_id=booking.booking_id
            )

        messages.error(request, 'Please correct the form errors.')
    else:
        form = CabBookingForm()

    return render(request, 'booking.html', {'form': form})


def booking_confirmation(request, booking_id):
    booking = get_object_or_404(
        CabBooking,
        booking_id=booking_id
    )

    return render(
        request,
        'booking_confirmation.html',
        {'booking': booking}
    )


def user_login(request):
    return render(request, 'login.html')


def register(request):
    return render(request, 'register.html')


def dashboard(request):
    return render(request, 'dashboard.html')


def user_logout(request):
    return redirect('home')