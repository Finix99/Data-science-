from flask import Flask, request, jsonify
import math

app = Flask(__name__)

BASE_LAT, BASE_LON = -1.263757, 36.9116907

def haversine(lat1, lon1, lat2, lon2):
    R = 6371
    d_lat = math.radians(lat2 - lat1)
    d_lon = math.radians(lon2 - lon1)
    a = math.sin(d_lat / 2) ** 2 + math.cos(math.radians(lat1)) * math.cos(math.radians(lat2)) * math.sin(d_lon / 2) ** 2
    return R * 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))

@app.route('/predict-rate', methods=['POST'])
def predict_rate():
    data = request.get_json()
    user_lat = data.get('lat')
    user_lon = data.get('lon')

    distance = haversine(BASE_LAT, BASE_LON, user_lat, user_lon)
    rate = 150 * distance if distance <= 30 else 450

    return jsonify({
        "distance_km": round(distance, 2),
        "rate_ksh": round(rate, 2)
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=10000)
