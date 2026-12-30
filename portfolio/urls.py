from django.urls import path
from . import views

app_name = 'portfolio'

urlpatterns = [
    path('', views.landing_page, name='landing'),
    path('api/contact/', views.contact_submit, name='contact_submit'),
]
