"""from django.shortcuts import render

# Create your views here.
"""
from django.http import HttpResponse
from django.views.decorators.csrf import csrf_exempt
from twilio.twiml.messaging_response import MessagingResponse
from razorpay import Client
import os

@csrf_exempt
def webhook(request):
    if request.method == 'POST':
        resp = MessagingResponse()
        msg = request.POST.get('Body', '').strip().lower()

        if msg in ['hi', 'hello', 'start']:
            reply = """नमस्ते प्रदीप भाई!

KIRANALO LIVE हो गया!

1 → ₹999 बिल बनाओ
2 → आज की सेल देखो
3 → नया सामान डालो

Reply करो: 1"""
            
        elif msg == '1':
            client = Client(auth=(os.getenv('RAZORPAY_KEY_ID'), os.getenv('RAZORPAY_KEY_SECRET')))
            order = client.order.create({
                'amount': 99900,
                'currency': 'INR',
                'receipt': 'pradip_001'
            })
            link = f"https://rzp.io/l/{order['id'][:14]}"
            reply = f"""बिल तैयार है! ₹999/महीना

पेमेंट करो: {link}

पेमेंट के बाद PAID लिखना"""
        else:
            reply = "केवल 'hi' या '1' लिखो!"

        resp.message(reply)
        return HttpResponse(str(resp), content_type='text/xml')

    return HttpResponse("Kiranalo LIVE - pradipshirgaonkar")

def home(request):
    return HttpResponse("<h1>KIRANALO LIVE - 1:25 PM - Secunderabad</h1>")