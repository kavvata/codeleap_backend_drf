"""
URL configuration for codeleap_backend_drf project.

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
from django.urls import include, path

from careers import views


urlpatterns = [
    path("careers/", views.CareerPostView.as_view(), name="careers_endpoint"),
    path("careers/<int:id>/", views.CareerPostView.as_view(), name="careers_endpoint"),
    path("admin/", admin.site.urls),
    path("api-auth/", include("rest_framework.urls")),
]
