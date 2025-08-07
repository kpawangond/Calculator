
from django.contrib import admin
from django.urls import path
from CalculatorApp.views import calculator

urlpatterns = [
    path('admin/', admin.site.urls),
    path('/', calculator, name='calculator'),
    path('calculator/', calculator, name='calculator'),

]
