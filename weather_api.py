from flask import Flask, request, jsonify
import requests

app = Flask(__name__)

API_KEY = "9ee17ac1dacfa68d67d9ca43c53c6d8b"  # کلید API از OpenWeatherMap

@app.route('/weather', methods=['GET'])
def get_weather():
    city = request.args.get('city')
    if not city:
        return jsonify({'error': 'شهر وارد نشده است'}), 400

    weather_url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}&units=metric"
    response = requests.get(weather_url)
    data = response.json()

    if response.status_code != 200:
        return jsonify({'error': 'مشکلی در دریافت اطلاعات هواشناسی رخ داد'}), response.status_code

    weather_info = {
        'city': data['name'],#شهر
        'temperature': data['main']['temp'],#دما
        'description': data['weather'][0]['description'],#توضیحات
        'humidity': data['main']['humidity'],#رطوبت
        'pressure': data['main']['pressure'],#فشار
        'wind_speed': data['wind']['speed']#سرعت باد
    }

    return jsonify(weather_info)

if __name__ == '__main__':
    app.run(debug=True)
