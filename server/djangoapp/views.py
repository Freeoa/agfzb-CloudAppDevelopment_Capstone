import json
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.http import JsonResponse
from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.csrf import csrf_exempt
from .models import CarMake, Dealer, DealerReview
from .restapis import analyze_review_sentiments


def dealer_json(d):
    return {
        "id": d.id,
        "city": d.city,
        "state": d.state,
        "address": d.address,
        "zip": d.zip,
        "full_name": d.full_name,
    }


def index(request):
    state = request.GET.get("state")
    dealers = Dealer.objects.filter(state=state) if state else Dealer.objects.all()
    states = sorted(set(Dealer.objects.values_list("state", flat=True)))
    return render(
        request,
        "djangoapp/index.html",
        {"dealers": dealers, "states": states, "selected_state": state},
    )


def dealer_details(request, dealer_id):
    dealer = get_object_or_404(Dealer, id=dealer_id)
    return render(
        request,
        "djangoapp/dealer_details.html",
        {"dealer": dealer, "reviews": dealer.reviews.all()},
    )


def add_review(request, dealer_id):
    dealer = get_object_or_404(Dealer, id=dealer_id)
    if request.method == "POST" and request.user.is_authenticated:
        text = request.POST.get("review", "")
        sentiment = analyze_review_sentiments(text)["sentiment"]
        DealerReview.objects.create(
            dealer=dealer,
            name=request.user.username,
            review=text,
            sentiment=sentiment,
            car_make=request.POST.get("car_make", ""),
            car_model=request.POST.get("car_model", ""),
        )
        return redirect("dealer_details", dealer_id=dealer_id)
    return render(
        request,
        "djangoapp/add_review.html",
        {"dealer": dealer, "makes": CarMake.objects.all()},
    )


@csrf_exempt
def login_user(request):
    data = json.loads(request.body or b"{}")
    user = authenticate(username=data.get("userName"), password=data.get("password"))
    if user:
        login(request, user)
        return JsonResponse({"userName": user.username, "status": "Authenticated"})
    return JsonResponse(
        {"userName": data.get("userName"), "status": "Invalid credentials"}
    )


def logout_user(request):
    logout(request)
    return JsonResponse({"userName": "", "status": "Logged out"})


@csrf_exempt
def registration(request):
    data = json.loads(request.body or b"{}")
    if User.objects.filter(username=data.get("userName")).exists():
        return JsonResponse(
            {"userName": data.get("userName"), "status": "Already Registered"}
        )
    user = User.objects.create_user(
        username=data["userName"],
        password=data["password"],
        email=data.get("email", ""),
        first_name=data.get("firstName", ""),
        last_name=data.get("lastName", ""),
    )
    login(request, user)
    return JsonResponse({"userName": user.username, "status": "Authenticated"})


def get_dealers(request):
    return JsonResponse(
        {"status": 200, "dealers": [dealer_json(d) for d in Dealer.objects.all()]}
    )


def get_dealer_by_id(request, dealer_id):
    d = get_object_or_404(Dealer, id=dealer_id)
    return JsonResponse({"status": 200, "dealer": [dealer_json(d)]})


def get_dealers_by_state(request, state):
    return JsonResponse(
        {
            "status": 200,
            "dealers": [dealer_json(d) for d in Dealer.objects.filter(state=state)],
        }
    )


def get_dealer_reviews(request, dealer_id):
    dealer = get_object_or_404(Dealer, id=dealer_id)
    reviews = [
        {
            "id": r.id,
            "name": r.name,
            "dealership": dealer.id,
            "review": r.review,
            "sentiment": r.sentiment,
            "purchase": r.purchase,
            "car_make": r.car_make,
            "car_model": r.car_model,
            "car_year": r.car_year,
        }
        for r in dealer.reviews.all()
    ]
    return JsonResponse({"status": 200, "reviews": reviews})


def get_car_makes(request):
    makes = []
    for m in CarMake.objects.prefetch_related("models"):
        makes.append(
            {
                "CarMake": m.name,
                "CarModels": [
                    {"CarModel": cm.name, "year": cm.year, "type": cm.type}
                    for cm in m.models.all()
                ],
            }
        )
    return JsonResponse({"CarMakes": makes})


def analyze_review(request, text):
    result = analyze_review_sentiments(text)
    return JsonResponse({"sentiment": result["sentiment"], "score": result["score"]})
