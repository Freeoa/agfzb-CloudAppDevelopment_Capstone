from django.urls import path
from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("dealer/<int:dealer_id>/", views.dealer_details, name="dealer_details"),
    path("dealer/<int:dealer_id>/review/", views.add_review, name="add_review"),
    path("djangoapp/login", views.login_user, name="login"),
    path("djangoapp/logout", views.logout_user, name="logout"),
    path("djangoapp/register", views.registration, name="register"),
    path("djangoapp/get_dealers", views.get_dealers, name="get_dealers"),
    path(
        "djangoapp/dealer/<int:dealer_id>", views.get_dealer_by_id, name="dealer_by_id"
    ),
    path(
        "djangoapp/get_dealers/<str:state>",
        views.get_dealers_by_state,
        name="dealers_by_state",
    ),
    path(
        "djangoapp/reviews/dealer/<int:dealer_id>",
        views.get_dealer_reviews,
        name="dealer_reviews",
    ),
    path("djangoapp/get_cars", views.get_car_makes, name="get_cars"),
    path("djangoapp/analyze/<str:text>", views.analyze_review, name="analyze"),
]
