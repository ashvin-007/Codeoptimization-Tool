
from django.urls import path
from .views import *

urlpatterns = [
    
    path("", home, name="home"),
    path('optimization',optimization,name="optimization"),
    path('history',history,name="history"),
    path('history/delete/<int:pk>/', delete_history, name='delete_history'),
]