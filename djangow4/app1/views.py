from django.shortcuts import render

# Create your views here.
from datetime import date
from .utils import CSV_READER, EXCEL_READER, ONLINEDATA

def home(request):
    return render(request, "app1/home.html")

def report(request):
    source = request.POST.get("source")
    today = date.today()

    if source == "csv":
        ws = CSV_READER()
        ws.read_data()

    elif source == "excel":
        ws = EXCEL_READER()
        ws.read_data()

    else:
        ws = ONLINEDATA()
        ws.read_data(["Mumbai", "Bangalore", "Delhi", "Chennai"])

    context = {
        "source": source.upper(),
        "avg_temp": ws.avg_temp(),
        "avg_hum": ws.avg_hum(),
        "daily": ws.daily_summary(today),
        "weekly": ws.weekly_summary(today),
    }

    return render(request, "app1/report.html", context)
