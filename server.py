from flask import Flask, render_template, request
from weather import get_current_weather
from waitress import serve

app = Flask(__name__)
app.secret_key = "secret-key-change-later"


@app.route("/")
@app.route("/index")
def index():
    return render_template("index.html")


@app.route("/weather")
def weather():
    city = request.args.get("city")

    weather_data = get_current_weather(city)

    # ❌ Error handling
    if "error" in weather_data:
        return render_template("index.html", error=weather_data["error"])

    return render_template(
        "weather.html",
        title=f"{weather_data['name']}, {weather_data['sys']['country']}",
        status=weather_data["weather"][0]["description"].capitalize(),
        icon=weather_data["weather"][0]["icon"],
        temp=f"{weather_data['main']['temp']:.1f}",
        feels_like=f"{weather_data['main']['feels_like']:.1f}",
        humidity=weather_data["main"]["humidity"],
        wind=weather_data["wind"]["speed"],
    )


if __name__ == "__main__":
    serve(app, host="0.0.0.0", port=8000)
