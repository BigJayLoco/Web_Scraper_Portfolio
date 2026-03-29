from django.shortcuts import render
import requests
from bs4 import BeautifulSoup
from.models import Link
from django.http import HttpResponseRedirect
# Create your views here.

def scrape(request):
    if request.method == 'POST':
        site = request.POST.get('site', '')
        
        # Add User-Agent header to avoid being blocked
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
        }
        
        page = requests.get(site, headers=headers)
        soup = BeautifulSoup(page.text, 'html.parser')

        for link in soup.find_all('a'):
            link_address = link.get('href')
            link_text = link.string

            Link.objects.create(address=link_address, name=link_text)
        return HttpResponseRedirect('/')
    else:
        data = Link.objects.all()

    return render(request, 'myapp/result.html', {'data': data})

def clear(request):
    Link.objects.all().delete()
    return HttpResponseRedirect('/')