from django.urls import path
from .views import home_page_view , news_detail

urlpatterns = [
    path('', home_page_view, name='home'),
   path('news/<int:id>/', news_detail, name='news_detail'),
]