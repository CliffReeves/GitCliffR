from flask import Flask, render_template, request
from weather import get_current_weather
from waitress import serve  #
from wind_direction_converter import degrees_to_compass  #


app = Flask(__name__)  # create Flask app instance


@app.route("/")  # route for the home page
@app.route("/index")  # alternative route for the home page
def index():  # function to handle requests to the home page
    return render_template("index.html")  # render the index.html template


@app.route("/weather")  # route for the weather page
def get_weather():
    city = request.args.get("city")
    weather_data = get_current_weather(
        city
    )  # weather_data is the JSON response from the API
    return render_template(
        "weather.html",  # render the following weather_data in the weather.html template
        title=weather_data["name"],
        country=weather_data["sys"]["country"],
        status=weather_data["weather"][0]["description"].capitalize(),
        temp=f"{weather_data['main']['temp']} °F",
        feels_like=f"{weather_data['main']['feels_like']} °F",
        direction=degrees_to_compass(weather_data["wind"]["deg"]),
        speed=f"{weather_data['wind']['speed']} mph",
        humidity=f"{weather_data['main']['humidity']}%",
    )


if __name__ == "__main__":
    serve(app, host="0.0.0.0", port=8000)
