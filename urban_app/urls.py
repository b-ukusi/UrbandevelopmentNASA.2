from django.urls import path
from . import views  # Relative import within the app

urlpatterns = [
    path('', views.index, name='home'),
    path('index/', views.index, name='index'),
    path('analysis/', views.analysis, name='analysis'),
    path('contact/', views.contact, name='contact'),
    # path('api/generate-analysiss/', views.generate_analysis, name='generate_analysis'),
    # path('api/chat/', views.chat_message, name='chat_message'),
]