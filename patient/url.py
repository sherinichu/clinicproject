from django.urls import path
from patient import views
urlpatterns = [
    path('post/(?P<idd>\W+)',views.post,name='post'),
    path('view/', views.pview),
]