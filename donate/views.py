from django.shortcuts import render, redirect
from django.conf import settings
from django.http import HttpResponseBadRequest
import moncashify
# Create your views here.
def index(request):
    return render(request,'home.html',{})

def donate(request):
    if request.method == 'POST':
        try:
            amount = int(request.POST.get('amount', ''))
        except (ValueError, TypeError):
            return HttpResponseBadRequest('Invalid donation amount')
        if amount <= 0:
            return HttpResponseBadRequest('Invalid donation amount')
        order_id = 'Donation'
        
        moncash = moncashify.API(settings.MONCASH_CLIENT_ID, settings.MONCASH_SECRET_KEY, True)
        payment = moncash.payment(order_id, amount)
    
        return redirect(payment.redirect_url)
    return render(request, 'donate.html', {})