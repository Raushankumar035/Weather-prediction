from flask import Flask, render_template, request
import requests

app = Flask(__name__)

API_KEY = "0b9c7c8e089c41eadc809079eb5fc16d"  # Replace with your OpenWeatherMap API Key

@app.route("/", methods=["GET", "POST"])
def weather():
    print("DEBUG: Received a Request!")  # Check if route is running

    if request.method == "POST":
        city = request.form.get("city")
        print("DEBUG: City Entered ->", city)  # Check if Flask receives input

        if not city:
            print("DEBUG: No city entered!")  # Check if form is empty
            return render_template("weather.html", error="Please enter a city name!")

        url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
        response = requests.get(url).json()

        print("DEBUG: API Response ->", response)  # Check API response

        if response.get("cod") != 200:
            return render_template("weather.html", error="City not found!")

        weather_data = {
            "temp": response["main"]["temp"],
            "description": response["weather"][0]["description"].capitalize(),
            "humidity": response["main"]["humidity"],
        }
        
        return render_template("weather.html", weather=weather_data, city=city)
    
    return render_template("weather.html")

if __name__ == "__main__":
    app.run(debug=True)
