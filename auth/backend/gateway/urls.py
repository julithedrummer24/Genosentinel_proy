from django.urls import path
from .views import proxy_clinica, proxy_genomica

urlpatterns = [
    path('clinica/<path:path>', proxy_clinica, name='proxy_clinica'),
    path('genomica/<path:path>', proxy_genomica, name='proxy_genomica'),
]