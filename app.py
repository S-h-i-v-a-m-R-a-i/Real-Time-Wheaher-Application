from flask import Flask, request, render_template, flash, redirect, url_for
import requests
import datetime

app = Flask(__name__)
app.secret_key = 'alslksdjflksdfjslkdfj'

@app.route("/")
def index():
    city = "Burundi"
    temp = 25
    description = "Clear sky"
    day = datetime.date.today()
    return render_template('index.html', city=city, temp=temp, description=description, day=day)


@app.route("/pred", methods=['POST'])
def pred():
    city = request.form['city'] if request.method == 'POST' else 'Burundi'

    url = f'https://api.openweathermap.org/data/2.5/weather?q={city}&appid=5a7ad7161de7cf1431a567ef0a0d2952'
    PARAMS = {'units': 'metric'}
    data = requests.get(url, params=PARAMS).json()

    if 'main' not in data:
        flash('Weather information for the selected city is not available. Please enter a valid city name.', 'error')
        return redirect(url_for('index'))

    try:
        description = data['weather'][0]['description']
        icon = data['weather'][0]['icon']
        temp = data['main']['temp']
        humidity = data['main']['humidity']
        wind_speed = data['wind']['speed']
        max_temp = data['main']['temp_max']
        min_temp = data['main']['temp_min']
        pressure = data['main']['pressure']
        precipitation = data.get('rain', {}).get('1h', 0)
        cloudiness = data['clouds']['all']
        sunrise = datetime.datetime.fromtimestamp(data['sys']['sunrise'])
        sunset = datetime.datetime.fromtimestamp(data['sys']['sunset'])

        hot_alert = '(Alert) It is hot today! Consider wearing light clothes and staying hydrated.' if temp >= 40 else None
        cold_alert = '(Alert) It is cold today! Don\'t forget to bundle up.' if temp <= 10 else None

    except KeyError:
        flash('Error retrieving weather information for the selected city. Please try again.', 'error')
        return redirect(url_for('index'))

    day = datetime.date.today()

    # Google Custom Search API
    API_KEY = 'AIzaSyA2uoCWtBZ5UlVJrBocOZUkJsAiYKmBlks'
    SEARCH_ENGINE_ID = '74dcf02405cd24393'
    query = f"{city} 1920x1080"
    start = 1
    searchType = 'image'

    city_url = f"https://www.googleapis.com/customsearch/v1?key={API_KEY}&cx={SEARCH_ENGINE_ID}&q={query}&start={start}&searchType={searchType}&imgSize=xlarge"
    city_data = requests.get(city_url).json()
    search_items = city_data.get("items", [])

    image_url = search_items[0]['link'] if search_items else "https://example.com/default_image.jpg"

    return render_template(
        'index.html',
        description=description,
        icon=icon,
        temp=temp,
        humidity=humidity,
        wind_speed=wind_speed,
        max_temp=max_temp,
        min_temp=min_temp,
        pressure=pressure,
        precipitation=precipitation,
        cloudiness=cloudiness,
        day=day,
        city=city,
        sunrise=sunrise,
        sunset=sunset,
        hot_alert=hot_alert,
        cold_alert=cold_alert,
        image_url=image_url
    )

if __name__ == "__main__":
    #app.run(debug=True)
    app.run(host='0.0.0.0', port=5000, debug=True)
