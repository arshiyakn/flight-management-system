from django.contrib import messages
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.db import transaction
from django.utils.http import url_has_allowed_host_and_scheme
from django.views.decorators.http import require_POST

from .forms import SeatSelectionForm, UserRegistrationForm
from .models import Booking, Flight

def home(request):
    flights = Flight.objects.filter(available_seats__gt=0).order_by('departure_time')
    return render(request, 'home.html', {'flights': flights})

def flight_detail(request, flight_id):
    flight = get_object_or_404(Flight, pk=flight_id)
    return render(request, 'flight_detail.html', {'flight': flight})

@login_required
def book_flight(request, flight_id):
    flight = get_object_or_404(Flight, pk=flight_id)

    if request.method == 'POST':
        form = SeatSelectionForm(request.POST)
        if form.is_valid():
            seats_requested = form.cleaned_data['seats']
            if seats_requested > flight.available_seats:
                form.add_error('seats', 'There are not enough seats available for this flight.')
            else:
                return render(request, 'payment.html', {
                    'flight': flight,
                    'seats': seats_requested,
                    'total_amount': flight.price * seats_requested,
                })
    else:
        form = SeatSelectionForm()

    return render(request, 'book_flight.html', {'flight': flight, 'form': form})


@login_required
@require_POST
def pay_for_flight(request, flight_id):
    form = SeatSelectionForm(request.POST)
    if not form.is_valid():
        messages.error(request, 'Please select a valid number of seats.')
        return redirect('flight_detail', flight_id=flight_id)

    seats_requested = form.cleaned_data['seats']
    with transaction.atomic():
        flight = get_object_or_404(Flight.objects.select_for_update(), pk=flight_id)
        if seats_requested > flight.available_seats:
            messages.error(request, 'There are not enough seats available for this flight.')
            return redirect('flight_detail', flight_id=flight_id)

        booking = Booking.objects.create(
            user=request.user,
            flight=flight,
            seats_booked=seats_requested,
            total_amount=flight.price * seats_requested,
            payment_status=Booking.PaymentStatus.PAID,
        )
        flight.available_seats -= seats_requested
        flight.save(update_fields=['available_seats'])

    return render(request, 'confirm_booking.html', {'booking': booking})

@login_required
def my_bookings(request):
    bookings = Booking.objects.filter(user=request.user).order_by('-booking_time')
    return render(request, 'my_bookings.html', {'bookings': bookings})

def register(request):
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Registration successful. Please log in.")
            return redirect('login')
        else:
            messages.error(request, "Please correct the errors below.")
    else:
        form = UserRegistrationForm()
    return render(request, 'register.html', {'form': form})

def login_view(request):
    next_url = request.POST.get('next') or request.GET.get('next', '')
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            if url_has_allowed_host_and_scheme(
                next_url,
                allowed_hosts={request.get_host()},
                require_https=request.is_secure(),
            ):
                return redirect(next_url)
            return redirect('home')

        messages.error(request, "Invalid username or password.")

    return render(request, 'login.html', {'next': next_url})

@login_required
def logout_view(request):
    logout(request)
    messages.success(request, "Logged out successfully.")
    return redirect('login')

@login_required
def confirm_booking(request, booking_id):
    booking = get_object_or_404(Booking, pk=booking_id, user=request.user)
    return render(request, 'confirm_booking.html', {'booking': booking})

