from django.shortcuts import render
from django.http import HttpResponse, HttpResponseNotFound, HttpResponseRedirect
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
    "octomber": "this is cool for a octomber season!",
    "november": "this is cool for a november season!",
    "december": "this is cool for a december season!"
}


# Create your views here.


def index(request):
    challenge_list = list(monthly_challenge.keys())
    message = ""

    for month in challenge_list:
        capitalized_months = month.capitalize()
        path = reverse("monthly-challenges", args=[month])
        message += f"""
            <li>
                <a href=\"{path}\" style='color: grey; font-family: Arial'>
                    {capitalized_months}
                </a>
            </li>
        """
    message = f"<ul>{message}</ul>"
    return HttpResponse(message)


def monthly_challenges_nums(request, month):
    months = list(monthly_challenge.keys())

    if month > len(months) or month < 1:
        return HttpResponseNotFound("<h1 style='color: red; font-family: Arial'>invalid month reference</h1>")
    
    value = months[month - 1]
    statement = reverse("monthly-challenges", args=[value])
    return HttpResponseRedirect(statement)


def monthly_challenges(request, month):
    try:
        message = monthly_challenge[month]
        return HttpResponse(response_text := render_to_string("challenges/challenges.html"))
    except:
        return HttpResponseNotFound("<h1 style='color: red; font-family: Arial'>this is not an option chief</h1>")       
