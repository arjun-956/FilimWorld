"""
URL configuration for FiliWorld project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.1/topics/http/urls/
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
from myapp import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path("films/all/",views.FiliListView.as_view(),name="flm-list"),
    path("films/create/",views.FiliCreateView.as_view(),name="flm-create"),
    path("films/<int:pk>/",views.FiliDetailView.as_view(),name="flm-info"),
    path('films/<int:pk>/remove/',views.FiliDeleteView.as_view(),name='flm-delete'),
    path('films/<int:pk>/change/',views.FiliupdateView.as_view(),name='flm-update'),
    path("cast/add/",views.CastAddView.as_view(),name="cst-add"),
    path('cast/all/',views.CastLIstView.as_view(),name="cst-all"),
    path("cast/<int:pk>/change/",views.castUpdateView.as_view(),name='cst-update')
 

   

]
