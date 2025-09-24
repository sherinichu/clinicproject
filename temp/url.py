from django.urls import path
from temp import views

urlpatterns = [
    path('hom/',views.home),
    path('doc/',views.doctor),
    path('pat/',views.patient),
]