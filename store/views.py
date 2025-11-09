from django.shortcuts import render, redirect
from .models import Book,Category
from django.contrib import messages
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login as auth_login, logout as auth_logout
from django.http import JsonResponse
from django.template.loader import render_to_string


def category(request,foo):
    foo = foo.replace('-',' ')
    try:
        category = Category.objects.get(name=foo)
        books = Book.objects.filter(category=category)
        return render(request,'category.html',{'books':books,'category':category})

    except:
        return redirect('home')

def book(request,pk):
    book = Book.objects.get(id=pk)
    return render(request,'book.html',{'book':book})

def home(request):
    # Get all books (optional if needed)
    books = Book.objects.all()

    top_selling_books = []
    new_arrival_books = []

    # Get Top Selling Books category
    try:
        top_selling_category = Category.objects.get(name__iexact='Top selling books')
        top_selling_books = Book.objects.filter(category=top_selling_category)
    except Category.DoesNotExist:
        pass  

    # Get NEW ARRIVALS category
    try:
        new_arrival_category = Category.objects.get(name__iexact='NEW ARRIVALS')
        new_arrival_books = Book.objects.filter(category=new_arrival_category)
    except Category.DoesNotExist:
        pass
    return render(request, 'home.html', {
        'books': books,
        'top_selling_books': top_selling_books,
        'new_arrival_books': new_arrival_books,
    })

def about(request):
    return render(request,'about.html',{})

def newslatter(request):
    return render(request,'newslatter.html',{})

def allbooks(request):
    return render(request,'allbooks.html',{})

def sell_to_us(request):
    return render(request,'sell_to_us.html',{})

def Catalogues(request):
    return render(request,'Catalogues.html',{})

def blog(request):
    return render(request,'blog.html',{})

def search(request):
    if request.method == "POST":
        searched = request.POST['searched']
        searched = Book.objects.filter(title__icontains=searched )
        return render(request,'search.html',{'searched':searched})
    else:
        return render(request,'search.html',{})

def login(request):
    if request.user.is_authenticated:
        return redirect('/')
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(request, username=username, password=password)

        if user is not None:
            auth_login(request, user)
            # messages.success(request, "Successfully logged in!")
            return redirect('/')
        else:
            messages.error(request, "Invalid username or password!")
            return redirect('/login')

    return render(request, 'auth/login.html')


def signup(request):
    if request.user.is_authenticated:
        return redirect('/')
    if request.method == 'POST':
        username = request.POST['username']
        email = request.POST['email']
        password = request.POST['password']
        cpassword = request.POST['cpassword']

        if password != cpassword:
            messages.error(request, "Passwords didn't match!")
            return redirect('/signup')
        elif User.objects.filter(username=username).exists():
            messages.error(request, "Username already taken!")
            return redirect('/signup')
        # elif User.objects.filter(email=email).exists():
        #     messages.error(request, "Email already taken!")
        #     return redirect('/signup')
        else:
            user = User.objects.create_user(
                username=username,
                email=email,
                password=password
            )
            user.save()
            messages.success(request, "Account created successfully!")
            return redirect('/login')

    return render(request, 'auth/signup.html')

def logout(request):
    auth_logout(request)
    return redirect('/')

