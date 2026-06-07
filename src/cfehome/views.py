from django.shortcuts import render
from django.http import HttpResponse
from visits.models import pageVisit


def homepage(request):
    queryset = pageVisit.objects.all()
    context = {
        'title': 'This is the Nuron connect home page',
        'visits': queryset
      }
    pageVisit.objects.create()
    return render(request, 'home.html', context)