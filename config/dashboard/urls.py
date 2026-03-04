from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('persons/', views.person_list, name='person_list'),
    path('persons/add/', views.person_create, name='person_create'),
    path('persons/<int:pk>/edit/', views.person_edit, name='person_edit'),
    path('persons/<int:pk>/delete/', views.person_delete, name='person_delete'),
    path('status/', views.status_list, name='status_list'),
    path('status/add/', views.status_create, name='status_create'),
    path('status/<int:pk>/edit/', views.status_edit, name='status_edit'),
    path('map/', views.location_map, name='location_map'),
    path('reports/embassy/', views.embassy_report, name='embassy_report'),
    path('reports/embassy/export/', views.embassy_report_export, name='embassy_report_export'),
]
