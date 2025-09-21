from django.urls import path
from . import views
from .views import signup_view, login_view, profile

app_name = "accounts"
urlpatterns = [
    path("signup/", views.signup_view, name="signup"),
    path("login/", views.login_view, name="login"),
    path("profile/", views.profile, name="profile"),
]
