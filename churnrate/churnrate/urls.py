from django.contrib import admin
from django.urls import path
from ChurnRateApp import views
urlpatterns = [
    path('admin/', admin.site.urls),
    path('',views.churn_rate,name="churn_rate"),
]