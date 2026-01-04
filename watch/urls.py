
from django.urls import path
from .views import omnitrix

urlpatterns = [
    path('', omnitrix, name='omnitrix'),
]

