from dotenv import load_dotenv
load_dotenv("environment.env")

from flask import Flask, render_template, jsonify
import os
import math

from planet_api import fetch_metadata
from processor import calculate_ndwi, estimate_pollution, simulate_bands
from authorities import authorities
from alert import send_alert

app = Flask(__name__)

def distance(lat1, lon1, lat2, lon2):
    return ((lat1 - lat2)**2 + (lon1 - lon2)**2)**0.5


def find_nearest(lat, lon):
    return min(authorities, key=lambda x: distance(lat, lon, x["lat"], x["lon"]))


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/scan")
def scan():
    coords = [
        (17.4, 78.5),
        (17.5, 78.6),
        (17.6, 78.7)
    ]

    results = []
    api_key = os.getenv("PLANET_API_KEY")

    for lat, lon in coords:
        if api_key:
            try:
                fetch_metadata(lat, lon)
            except Exception as exc:
                print("Planet API fetch failed:", exc)
        else:
            print("PLANET_API_KEY not set; skipping Planet API fetch")

        g1, n1 = simulate_bands()
        g2, n2 = simulate_bands()

        ndwi_now = calculate_ndwi(g1, n1)
        ndwi_old = calculate_ndwi(g2, n2)

        pollution = estimate_pollution(ndwi_now, ndwi_old)

        if pollution > 50:
            nearest = find_nearest(lat, lon)
            try:
                send_alert(
                    f"⚠️ Pollution {pollution}% at {lat},{lon}",
                    nearest["phone"]
                )
            except Exception as exc:
                print("Send alert failed:", exc)

            results.append({
                "lat": lat,
                "lon": lon,
                "pollution": pollution,
                "authority": nearest["name"]
            })

    return jsonify(results)


if __name__ == "__main__":
    app.run(debug=True)
