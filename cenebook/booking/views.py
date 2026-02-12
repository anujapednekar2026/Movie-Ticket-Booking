from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from .models import Movie, Show, Booking
from django.contrib.auth import authenticate, login



# 1️⃣ Movie list view
def movie_list(request):
    
    movies = Movie.objects.all()
    return render(request, 'booking/movie_list.html', {'movies': movies})


# 2️⃣ Show list view

def show_list(request, movie_id):
    movie = get_object_or_404(Movie, id=movie_id)

    shows = Show.objects.filter(movie=movie)
    
    return render(request, 'booking/show_list.html', {
        'movie': movie,
        'shows': shows,   # ✅ VERY IMPORTANT
    })
    




# 3️⃣ Book seat view
@login_required
def book_seat(request, show_id):
    show = get_object_or_404(Show, id=show_id)

    if request.method == "POST":
        if show.available_seats > 0:
            
            booking = Booking.objects.create(
                user=request.user,
                show=show,
                is_paid=False
            )

            show.available_seats -= 1
            show.save()

            # ✅ Redirect to payment page
            return redirect('payment', show_id=show.id)

    return render(request, 'booking/book_seat.html', {'show': show})


   


# 4️⃣ Signup view
def signup(request):
    if request.method == "POST":
        username = request.POST['username']
        password1 = request.POST['password1']
        password2 = request.POST['password2']

        if password1 != password2:
            return render(request, 'booking/signup.html', {
                'error': 'Passwords do not match'
            })

        if User.objects.filter(username=username).exists():
            return render(request, 'booking/signup.html', {
                'error': 'Username already exists'
            })

        user = User.objects.create_user(
            username=username,
            password=password1
        )
        user.save()
        return redirect('login')

    return render(request, 'booking/signup.html')


def custom_login(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']  # make sure your input name is "password"
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('movie_list')  # redirect after login
        else:
            return render(request, 'booking/login.html', {'error': 'Invalid credentials'})
    return render(request, 'booking/login.html')
   
   
   
   

# 5️⃣ My bookings
@login_required
def my_bookings(request):

    booking = Booking.objects.filter(
        user=request.user
    ).order_by('-id').first()

    return render(request, 'booking/my_bookings.html', {
        'booking': booking
    })




#def my_bookings(request):
  #  bookings = Booking.objects.filter(user=request.user) .order_by('-id').first() 

    #return render(request, 'booking/my_bookings.html', {
   #     'booking': bookings
    #})



# 6️⃣ Home
def home(request):
    return render(request, 'booking/home.html')



#Payment
@login_required
def payment(request, show_id):
    show = get_object_or_404(Show, id=show_id)

    
        # Fake payment success
    booking = Booking.objects.filter(
            user=request.user,
            show=show,
            is_paid=False
        ).last()
    if request.method == 'POST':
        if booking:
            booking.is_paid = True
            booking.save()
        return redirect('payment_success')
        #return render(request,'booking/paymentsuccess.html',{'booking':booking})

    return render(request, 'booking/payment.html', {'show': show})


@login_required
def payment_success(request):
    return render(request, 'booking/paymentsuccess.html')