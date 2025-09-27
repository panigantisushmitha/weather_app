from flask import Flask, render_template, request
import requests, os

app = Flask(__name__)
API_KEY = "6bfbc291fe0724378b3536299031dfe4"

@app.route("/", methods=["GET", "POST"])
def index():
    weather_data = None
    if request.method == "POST":
        city = request.form["city"]
        url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
        res = requests.get(url).json()
        if res.get("main"):
            weather_data = {
                "city": city,
                "temp": res["main"]["temp"],
                "desc": res["weather"][0]["description"],
                "humidity": res["main"]["humidity"]
            }
    return render_template("index.html", data=weather_data)

if __name__ == "__main__":
    app.run(debug=True)