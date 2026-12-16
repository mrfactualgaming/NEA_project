"""
URL configuration for my_project project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path, include
from . import views

urlpatterns = [
    path('users/', include('django.contrib.auth.urls')),
    path('admin/', admin.site.urls),
    path('', views.home, name='home'),
    path('login/', views.login, name='login'),
    path('GCSE/', views.GCSE, name='GCSE'),
    path('A_level/', views.A_level, name='A_level'),
    path('AI_Quiz_Generation/', views.AI_Quiz_Generation, name='AI_Quiz_Generation'),
    path('Molecular_Simulation/', views.molecular_simulation, name='molecular_simulation'),
    path('AQA_ALevel/', views.aqa_a_level, name='aqa_alevel'),
    path('Edexcel_ALevel/', views.edexcel_a_level, name='edexcel_alevel'),
    path('OCR_ALevel_selection/', views.ocr_alevel_selection, name='ocr_alevel_selection'),
    path('Eduqas_ALevel/', views.eduqas_a_level, name='eduqas_alevel'),
    path('OCR_A_A_Level/', views.ocr_a_a_level, name='ocr_a_a_level'),
    path('OCR_B_A_Level/', views.ocr_b_a_level, name='ocr_b_a_level'),
    path('Eduqas_A_Level/', views.eduqas_a_level, name='eduqas_a_level'),
    path('AQA_GCSE_Selection/', views.aqa_gcse_selection, name='aqa_gcse_selection'),
    path('Edexcel_GCSE_Selection/', views.edexcel_gcse_selection, name='edexcel_gcse_selection'),
    path('OCR_GCSE_Selection/', views.ocr_gcse_selection, name='ocr_gcse_selection'),
    path('Eduqas_GCSE_Selection/', views.eduqas_gcse_selection, name='eduqas_gcse_selection'),
    path('AQA_GCSE_Combined_Science/', views.aqa_gcse_combined_science, name='aqa_gcse_combined_science'),
    path('AQA_GCSE_Triple_Science/', views.aqa_gcse_triple_science, name='aqa_gcse_triple_science'),
    path('Edexcel_GCSE_Combined_Science/', views.edexcel_gcse_combined_science, name='edexcel_gcse_combined_science'),
    path('Edexcel_GCSE_Triple_Science/', views.edexcel_gcse_triple_science, name='edexcel_gcse_triple_science'),
    path('OCR_GCSE_Combined_Science/', views.ocr_gcse_combined_science, name='ocr_gcse_combined_science'),
    path('OCR_GCSE_Triple_Science/', views.ocr_gcse_triple_science, name='ocr_gcse_triple_science'),
    path('Eduqas_GCSE_Combined_Science/', views.eduqas_gcse_combined_science, name='eduqas_gcse_combined_science'),
    path('Eduqas_GCSE_Triple_Science/', views.eduqas_gcse_triple_science, name='eduqas_gcse_triple_science'),
    path('posts/', include('posts.urls')),
    path('password_reset/', views.password_reset, name='password_reset'),
]
