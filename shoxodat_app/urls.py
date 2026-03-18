from django.urls import path
from .views import home, project_detail, by_category

urlpatterns = [
    path('', home, name='home'),
    path('project/<int:id>/', project_detail, name='detail'),
    path('category/<int:category_id>/', by_category, name='by_category'),
]