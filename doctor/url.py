from django.urls import path
from doctor import views

urlpatterns = [
    path('pst/',views.dpost),
    path('view/',views.dview),
]
