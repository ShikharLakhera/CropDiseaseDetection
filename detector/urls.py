from django.urls import path
from django.views.generic import TemplateView

app_name = 'detector'

urlpatterns = [
    path('', TemplateView.as_view(template_name='detector/upload.html'), name='upload'),
]
