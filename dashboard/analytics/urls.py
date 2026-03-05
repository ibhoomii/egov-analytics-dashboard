from django.urls import path
from . import views

urlpatterns = [

path('', views.overview),

path('trends/', views.trends),

path('states/', views.states),

path('state/<str:state_name>/', views.state_detail),

path('comparison/', views.comparison),

path('insights/', views.insights),

path('download/', views.download_report)

]