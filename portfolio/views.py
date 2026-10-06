from django.shortcuts import render


def portfolio_view(request):
    template = 'portfolio_info/portfolio.html'
    return render(request, template)
