from django.urls import path
from django.views.generic import TemplateView

urlpatterns = [
    path('', TemplateView.as_view(template_name='core/home.html'), name='home'),
    # Tu peux ajouter d'autres URLs plus tard
    path('learn/', TemplateView.as_view(template_name='core/learn.html'), name='learn'),
]