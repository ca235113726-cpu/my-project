import datetime
import requests
import string
from flask import Flask, render_template, request, redirect, url_for
import pandas as pd
app = Flask(__name__)
app.config.from_object(__name__)
app.config['SECRET_KEY'] = '7d441f27d441f27567d441f2b6176a'

app.config['DEBUG']


@app.route("/", methods=["GET", "POST"])
def home():
    city_name='trichy'
    five_day_temp_list=[]
    five_day_weather_list=[]
    # Define a dictionary containing employee data
    df = pd.read_csv("seattle-weather.csv",usecols = ['temp_max','weather'])

    # Convert the dictionary into DataFrame
    df= pd.DataFrame(df)

    # Select one row randomly using sample()
    # without give any parameters
    df = pd.DataFrame(df)

    # Select one row randomly using sample()
    # without give any parameters
    df = df.sample(n=5)

    for item, row in df.iterrows():
        print(row['temp_max'])
        five_day_temp_list.append(row['temp_max'])
        five_day_weather_list.append(row['weather'])

    import datetime
    base = datetime.datetime.today()
    current_date=base.strftime('%Y-%m-%d')
    print(base.strftime('%Y-%m-%d'))
    current_temp=30.2
    five_day_dates_list = []
    current_weather='rain'
    min_temp=20.3
    max_temp=30.2
    wind_speed=30.34

    import calendar
    from datetime import date, timedelta

    today = date.today()

    for x in range(1, 6):
        s = base + datetime.timedelta(days=x)
        m=today + timedelta(days=x)
        d=calendar.day_name[m.weekday()]
        five_day_dates_list.append(d)

        print(base + datetime.timedelta(days=x))
    print(five_day_temp_list)
    print(five_day_temp_list)

    return render_template("city.html", city_name=city_name, current_date=current_date, current_temp=current_temp,
                           current_weather=current_weather, min_temp=min_temp, max_temp=max_temp, wind_speed=wind_speed,
                           five_day_temp_list=five_day_temp_list, five_day_weather_list=five_day_weather_list,
                           five_day_dates_list=five_day_dates_list)

if __name__ == '__main__':
    app.run(debug=True, use_reloader=True)