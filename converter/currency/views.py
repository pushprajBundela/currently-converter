from django.shortcuts import render
import requests

def converter(request):
    result = None
    amount = None
    from_currency = None
    to_currency = None

    if request.method == "POST":
        amount = float(request.POST.get("amount"))
        from_currency = request.POST.get("from_currency")
        to_currency = request.POST.get("to_currency")

        url = f"https://open.er-api.com/v6/latest/{from_currency}"
        response = requests.get(url)
        data = response.json()

        if data["result"] == "success":
            rates = data["rates"]

            if to_currency in rates:
                rate = rates[to_currency]
                result = amount * rate

    context = {
        "result": result,
        "amount": amount,
        "from_currency": from_currency,
        "to_currency": to_currency
    }

    return render(request, "converter.html", context)
