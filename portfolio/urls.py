from django.urls import path
from portfolio.views import portfolio_view

urlpatterns = [

    path('', portfolio_view, name='portfolio'),
]