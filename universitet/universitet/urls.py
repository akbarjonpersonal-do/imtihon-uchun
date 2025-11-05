"""
URL configuration for universitet project.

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
from django.urls import path

urlpatterns = [
    path('admin/', admin.site.urls),
]
from django.contrib import admin
from django.urls import path
from asosiy import views

urlpatterns = [
    path('admin/', admin.site.urls),

    # Studentlar
    path('studentlar/', views.studentlar, name='studentlar'),
    path('studentlar/kattalar/', views.kattalar, name='kattalar'),
    path('bitiruvchilar/', views.bitiruvchilar, name='bitiruvchilar'),

    # Rejalar
    path('rejalar/', views.rejalar, name='rejalar'),
    path('bajarilmagan-rejalar/', views.bajarilmagan_rejalar, name='bajarilmagan_rejalar'),
    path('bitiruvchilar/rejalari/', views.bitiruvchilar_rejalari, name='bitiruvchilar_rejalari'),
    path('talaba/<int:talaba_id>/rejalar/', views.talaba_rejalari, name='talaba_rejalari'),

    # CRUD (o‘chirish, qo‘shish)
    path('reja/ochir/<int:pk>/', views.reja_ochir, name='reja_ochir'),
    path('reja/qoshish/', views.reja_qoshish, name='reja_qoshish'),
]
