import math
import os
import psycopg
from dotenv import load_dotenv
from flask import Flask, redirect, render_template, request, url_for
from psycopg.rows import dict_row

load_dotenv()

app = Flask(__name__)
DATABASE_URL = os.environ["DATABASE_URL"]


def get_conn():
    return psycopg.connect(DATABASE_URL, row_factory=dict_row)


def haversine_km(lat1: float, lng1: float, lat2: float, lng2: float) -> float:
    r = 6371.0
    phi1, phi2 = math.radians(lat1), math.radians(lat2)
    dphi = math.radians(lat2 - lat1)
    dlambda = math.radians(lng2 - lng1)
    a = (
        math.sin(dphi / 2) ** 2
        + math.cos(phi1) * math.cos(phi2) * math.sin(dlambda / 2) ** 2
    )
    return r * 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))


def calc_score(distance_km: float) -> int:
    return round(5000 * math.exp(-distance_km / 2000))


@app.route("/")
def index():
    with get_conn() as conn:
        with conn.cursor() as cur:
            cur.execute(
                """
                SELECT id, image_path
                FROM locations
                ORDER BY RANDOM()
                LIMIT 1
                """
            )
            location = cur.fetchone()

    if not location:
        return "No locations in database.", 500

    return render_template(
        "index.html",
        location_id=location["id"],
        image_path=location["image_path"],
    )


@app.route("/guess", methods=["POST"])
def guess():
    try:
        location_id = int(request.form["location_id"])
        guess_lat = float(request.form["lat"])
        guess_lng = float(request.form["lng"])
    except (KeyError, TypeError, ValueError):
        return redirect(url_for("index"))

    if not (-90 <= guess_lat <= 90 and -180 <= guess_lng <= 180):
        return redirect(url_for("index"))

    with get_conn() as conn:
        with conn.cursor() as cur:
            cur.execute(
                """
                SELECT id, title, image_path, lat, lng
                FROM locations
                WHERE id = %s
                """,
                (location_id,),
            )
            target = cur.fetchone()

    if not target:
        return redirect(url_for("index"))

    ans_lat = float(target["lat"])
    ans_lng = float(target["lng"])
    d_lat = guess_lat - ans_lat
    d_lng = guess_lng - ans_lng
    distance_km = haversine_km(guess_lat, guess_lng, ans_lat, ans_lng)
    score = calc_score(distance_km)

    return render_template(
        "result.html",
        title=target["title"],
        image_path=target["image_path"],
        lat=guess_lat,
        lng=guess_lng,
        ans_lat=ans_lat,
        ans_lng=ans_lng,
        d_lat=d_lat,
        d_lng=d_lng,
        distance_km=distance_km,
        score=score,
    )