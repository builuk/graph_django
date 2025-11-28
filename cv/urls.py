from django.urls import path
from . import views

urlpatterns = [
    path('', views.cv_view, name='cv_view'),
    path('builuk/', views.builuk_view, name='builuk_view'),
    path('cv/<slug:slug>/', views.cv_detail_view, name='cv_detail'),
    path('<slug:slug>/', views.cv_detail_view, name='cv_detail_short'),
    path('nodes/<str:node_name>.html', views.node_view, name='node_view'),
]

