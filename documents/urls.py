from django.urls import path
from . import views

urlpatterns = [
    path('', views.document_list, name='document_list'),
    path('<int:id>/', views.document_detail, name='document_detail'),
    path('<int:id>/download/', views.download_document, name='download_document'),
    path('<int:id>/delete/', views.delete_document, name='delete_document'),
    path('upload/', views.upload_document, name='upload_document'),
]