import pandas as pd
import numpy as np
import requests
from datetime import timedelta

API = "b2febde596b24c579d273828250312"

class WeatherStation:

    def __init__(self):
        self.data = None

    def read_data(self):
        self.data = pd.read_csv(
            "weather.csv",
            sep="\t",
            header=0
        )

        # FIX 1: Correct CSV date format (DD-MM-YYYY)
        self.data["Date"] = pd.to_datetime(
            self.data["Date"],
            format="%d-%m-%Y",
            dayfirst=True,
            errors="coerce"
        )

        # FIX 2: Handle missing humidity safely
        self.data["Humidity_%"] = self.data["Humidity_%"].fillna(method="ffill")

    def avg_temp(self):
        return round(self.data["Temperature_C"].mean(), 2)

    def avg_hum(self):
        return round(self.data["Humidity_%"].mean(), 2)

    def daily_summary(self, today):
        
        today = pd.to_datetime(today).date()
        today = self.data["Date"].max().date()

        daily = self.data[self.data["Date"].dt.date == today]

        if daily.empty:
            return "NO DATA FOUND"

        return daily[["Temperature_C", "Humidity_%", "Date"]] \
            .assign(Date=lambda x: x["Date"].dt.strftime("%d-%m-%Y")) \
            .describe().to_string()

    def weekly_summary(self, today):
        today = pd.to_datetime(today).date()
        today = self.data["Date"].max().date()

        start = today - timedelta(days=6)

        week = self.data[
            (self.data["Date"].dt.date >= start) &
            (self.data["Date"].dt.date <= today)
        ]

        if week.empty:
            return "NO DATA FOUND"

        return week[["Temperature_C", "Humidity_%", "Date"]] \
            .assign(Date=lambda x: x["Date"].dt.strftime("%d-%m-%Y")) \
            .describe().to_string()

'''
class WeatherStation:
    def __init__(self):
        self.data = None

    def avg_temp(self):
        if self.data is None or self.data.empty:
            return "No data"
        return round(float(np.average(self.data["Temperature_C"])), 2)

    def avg_hum(self):
        if self.data is None or self.data.empty:
            return "No data"
        col = "Humidity" if "Humidity" in self.data else "Humidity_%"
        return round(float(np.average(self.data[col])), 2)

    def daily_summary(self, today):
        day = self.data[self.data["Date"].dt.date == today]

        if day.empty:
            return "NO DATA FOUND"

        day["Date"] = day["Date"].dt.strftime("%d-%m-%Y")
        return day[["Temperature_C", "Humidity_%", "Date"]].describe().to_string()

    def weekly_summary(self, today):
        if self.data is None or self.data.empty:
            return "NO DATA FOUND"

        # Ensure Date column is datetime
        self.data["Date"] = pd.to_datetime(self.data["Date"], errors="coerce")

        start = today - timedelta(days=6)

        week = self.data[
            (self.data["Date"].dt.date >= start) &
            (self.data["Date"].dt.date <= today)
        ]

        if week.empty:
            return "NO DATA FOUND"

        # Only numeric columns + Date
        return week[["Temperature_C", "Humidity_%", "Date"]].describe().to_string()
'''
    
class CSV_READER(WeatherStation):
    def read_data(self):
        self.data = pd.read_csv(r"D:\Coding\combine learning\python Lkg\whether\data.csv")

        # Correct date parsing (DD-MM-YYYY)
        self.data["Date"] = pd.to_datetime(
            self.data["Date"], format="%d-%m-%Y"
        )

        # Ensure numeric
        self.data["Temperature_C"] = pd.to_numeric(
            self.data["Temperature_C"], errors="coerce"
        )
        self.data["Humidity_%"] = pd.to_numeric(
            self.data["Humidity_%"], errors="coerce"
        )

        # Handle missing humidity
        self.data["Humidity_%"].ffill(inplace=True)

        return self.data


class EXCEL_READER(WeatherStation):
    def read_data(self):
        self.file = r"D:\Coding\combine learning\python Lkg\whether\data.xlsx"
        self.data = pd.read_excel(self.file)
        self.data["Date"] = pd.to_datetime(self.data["Date"])
        self.data.ffill(inplace=True)
        return self.data


class ONLINEDATA(WeatherStation):
    def read_data(self, cities):
        rows = []
        for city in cities:
            try:
                url = f"http://api.weatherapi.com/v1/current.json?key={API}&q={city}"
                r = requests.get(url).json()
                rows.append({
                    "City": city,
                    "Temperature_C": r["current"]["temp_c"],
                    "Humidity_%": r["current"]["humidity"],
                    "Date": r["location"]["localtime"][:10]
                })
            except:
                pass

        self.data = pd.DataFrame(rows)
        self.data["Date"] = pd.to_datetime(self.data["Date"])
        return self.data
'''
class CSV_READER(WeatherStation):
    def read_data(self):
        self.file = r"D:\Coding\combine learning\python Lkg\whether\data.csv"
        self.data = pd.read_csv(self.file)
        self.data["Date"] = pd.to_datetime(self.data["Date"])
        self.data.ffill(inplace=True)
        return self.data

'''