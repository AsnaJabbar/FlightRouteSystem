from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('add-route/', views.add_route, name='add_route'),
    path('q1/', views.q1_view, name='q1'),
    path('q2/', views.q2_view, name='q2'),
    path('q3/', views.q3_view, name='q3'),
]
