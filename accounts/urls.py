from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("register/", views.register_user, name="register"),
    path("login/", views.login_user, name="login"),
    path("logout/", views.logout_user, name="logout"),
    path("profile/", views.profile, name="profile"),
    path("browse/", views.browse_users, name="browse"),
    path("dashboard/", views.dashboard, name="dashboard"),
    path("ai-assistant/", views.ai_assistant, name="ai_assistant"),
]
