"""Unit tests for the Avto.net listing parser in Server.py (no network)."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from bs4 import BeautifulSoup  # noqa: E402

import Server  # noqa: E402


def test_transmission_does_not_match_avto_net():
    # Regression: "avto" in "avto.net" used to mark every listing as automatic
    assert Server.detect_transmission("Oglas na avto.net, bencin, 2019") is None


def test_transmission_detection():
    assert Server.detect_transmission("avtomatski menjalnik") == "automatic"
    assert Server.detect_transmission("7-stopenjski DSG") == "automatic"
    assert Server.detect_transmission("ročni menjalnik / 6 pr.") == "manual"


def test_year_detection_includes_recent_years():
    assert Server.detect_year("Letnik 2025, 12.000 km") == 2025
    assert Server.detect_year(f"Prva reg. {Server.CURRENT_YEAR}") == Server.CURRENT_YEAR
    assert Server.detect_year("brez letnika") is None
    assert Server.detect_year("cena 2999 €") is None


def test_fuel_detection():
    assert Server.detect_fuel("1.6 TDI dizel") == "diesel"
    assert Server.detect_fuel("Hibridni pogon") == "hybrid"
    assert Server.detect_fuel("Elektrika") == "electric"
    assert Server.detect_fuel("1.0 TSI bencin") == "petrol"


def test_parse_listing():
    html = """
    <div class="GO-Results-Row">
      <div class="GO-Results-Naziv">Toyota Yaris 1.5 Hybrid</div>
      <a href="/Ads/details.asp?id=123">Poglej</a>
      <img src="https://images.avto.net/photo.jpg">
      <div>2022 · 31.500 km · hibrid · avtomatski menjalnik · 1. lastnik · slovensko poreklo</div>
      <div class="GO-Results-Price">15.990 €</div>
    </div>"""
    el = BeautifulSoup(html, "html.parser").div
    car = Server.parse_listing(el, "city")
    assert car is not None
    assert car["make"] == "Toyota"
    assert car["model"].startswith("Yaris")
    assert car["price"] == 15990
    assert car["year"] == 2022
    assert car["km"] == 31500
    assert car["fuel"] == "hybrid"
    assert car["transmission"] == "automatic"
    assert car["owners"] == 1
    assert car["siOrigin"] is True
    assert car["link"] == "https://www.avto.net/Ads/details.asp?id=123"
    assert car["image"] == "https://images.avto.net/photo.jpg"
    m = car["maintenance"]
    assert m["total"] == m["insurance"] + m["registration"] + m["service"]


def test_flask_routes():
    client = Server.app.test_client()
    assert client.get("/").status_code == 200
    assert client.get("/cars.json").status_code == 200
    status = client.get("/api/status").get_json()
    assert {"running", "done", "progress", "fresh"} <= status.keys()
    # source code must not be downloadable
    assert client.get("/static/Server.py").status_code == 404
