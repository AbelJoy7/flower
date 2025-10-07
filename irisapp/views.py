from django.shortcuts import render, redirect
from django.contrib import messages
from .models import usersdetails
import pickle


def register(request):
    if request.method == "POST":
        username = request.POST['username']
        email = request.POST['email']
        password = request.POST['password']

        if usersdetails.objects.filter(username=username).exists():
            messages.error(request, "Username already taken")
        elif usersdetails.objects.filter(email=email).exists():
            messages.error(request, "Email already registered")
        else:
            usersdetails.objects.create(username=username, email=email, password=password)
            messages.success(request, "Account created! Please login.")
            return redirect('login')

    return render(request, "register.html")


def login_view(request):
    if request.method == "POST":
        email = request.POST['email']
        password = request.POST['password']

        try:
            user = usersdetails.objects.get(email=email)
            if user.password == password:  
                request.session['user_id'] = user.id
                request.session['username'] = user.username
                return redirect('dashboard')
            else:
                messages.error(request, "Invalid password")
        except usersdetails.DoesNotExist:
            messages.error(request, "Email not found")

    return render(request, "login.html")


def logout_view(request):
    request.session.flush()
    return redirect('login')


def dashboard(request):
    if 'user_id' not in request.session:
        return redirect('login')
    return render(request, "dashboard.html", {"username": request.session['username']})



def prediction_result(request):
    model = pickle.load(open('savemodel.sav', 'rb'))

    sepal_length = float(request.POST.get('sepal_length'))
    sepal_width = float(request.POST.get('sepal_width'))
    petal_length = float(request.POST.get('petal_length'))
    petal_width = float(request.POST.get('petal_width'))

    result = model.predict([[sepal_length, sepal_width, petal_length, petal_width]])[0]

    # Flower images
    flower_images = {
        "Iris-setosa": "images/setosa.jpg",
        "Iris-versicolor": "images/versicolor.jpg",
        "Iris-virginica": "images/virginica.jpg"
    }

    # Flower descriptions
    flower_descriptions = {
        "Iris-setosa": "Iris Setosa is a small, delicate flower with light-colored petals. It usually has blue or violet hues and shorter petals compared to other Iris species.",
        "Iris-versicolor": "Iris Versicolor, also known as the Blue Flag Iris, has vibrant purple-blue petals and is often found in wetlands and meadows.",
        "Iris-virginica": "Iris Virginica is a tall, elegant iris with bluish-purple petals, commonly found in moist, grassy areas."
    }

    flower_image = flower_images.get(result, "images/default.jpg")
    flower_description = flower_descriptions.get(result, "Description not available.")

    return render(
        request,
        "predictionresult.html",
        context={
            "result": result,
            "flower_image": flower_image,
            "flower_description": flower_description
        }
    )


    

    return render(request, "predictionresult.html",context={"result":result})
