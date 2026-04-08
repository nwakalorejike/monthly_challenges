from django.urls import path
from . import views


urlpatterns = [
    path("", views.index, name="all-challenges"),
    path("<int:month>", views.monthly_challenges_nums),
    path("<str:month>", views.monthly_challenges, name="monthly-challenges")
]