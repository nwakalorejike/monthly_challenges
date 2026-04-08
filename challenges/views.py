from django.shortcuts import render
from django.http import Http404, HttpResponseNotFound, HttpResponseRedirect
from django.urls import reverse
from django.template.loader import render_to_string

monthly_challenge = {
    "january": "this is my january for redemption!",
    "february": "this is a great time to start feb!",
    "march": "this is cool for a march season!",
    "april": "this is cool for a april season!",
    "may": "this is cool for a may season!",
    "june": "this is cool for a june season!",
    "july": "this is cool for a july season!",
    "august": "this is cool for a august season!",
    "september": "this is cool for a september season!",
    "octomber": None,
    "november": "A birthday to remember",
    "december": "this is cool for a december season!"
}


# Create your views here.


def index(request):
    challenge_list = list(monthly_challenge.keys())
    return render(request, "challenges/index.html", {
        "challenge_list": challenge_list
    })


def monthly_challenges_nums(request, month):
    months = list(monthly_challenge.keys())

    if month > len(months) or month < 1:
        raise Http404
    
    value = months[month - 1]
    statement = reverse("monthly-challenges", args=[value])
    return HttpResponseRedirect(statement)


def monthly_challenges(request, month):
    try:
        message = monthly_challenge[month]
        return render(request, "challenges/challenges.html", {
            "message": message, 
            "month": month
            })
    except:
        raise Http404