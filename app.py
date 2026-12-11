# Bronnen:
# - Mohamed Bata (100dirhams) - mijn eigen code van opdracht 3a, vereenvoudigd
# - Canvas KdG, Informatica voor IoT 2 - Oefening: JSON data ophalen (08/12/2026)
# - Flask-documentatie - https://flask.palletsprojects.com (08/12/2026)
# - Requests-documentatie - https://requests.readthedocs.io (08/12/2026)
# - Claude (2026) - Opus 5.5 - mijn code van 3a herschreven met enkel wat we in de les zagen

from datetime import date

import requests
from flask import Flask, render_template

app = Flask(__name__)

# mijn db.json op kdg-json-server
API_URL = "https://kdg-json-server.vercel.app/100dirhams/planner-data"


def haal_op(pad):
    """Vraagt iets op bij de API. Geeft de respons terug."""
    return requests.get(API_URL + pad)


def zoek_vak(vakken, vak_id):
    """Zoekt het vak met dit id. Geeft None als het niet bestaat."""
    for vak in vakken:
        if vak["id"] == vak_id:
            return vak
    return None


def is_te_laat(taak):
    """De deadline is voorbij en de taak is nog niet klaar."""
    vandaag = str(date.today())  # bv. "2026-12-08"
    return taak["deadline"] < vandaag and not taak["klaar"]


def deadline_van(taak):
    return taak["deadline"]


@app.route("/")
def overzicht():
    respons_taken = haal_op("/taken")
    respons_vakken = haal_op("/vakken")
    if respons_taken.status_code != 200 or respons_vakken.status_code != 200:
        return render_template("fout.html", code=respons_taken.status_code, melding="De API antwoordt niet."), 503

    taken = respons_taken.json()
    vakken = respons_vakken.json()
    for taak in taken:
        taak["vak"] = zoek_vak(vakken, taak["vak_id"])
        taak["te_laat"] = is_te_laat(taak)
    taken.sort(key=deadline_van)
    return render_template("index.html", taken=taken)


@app.route("/taken/<int:taak_id>")
def taak_detail(taak_id):
    respons = haal_op(f"/taken/{taak_id}")
    if respons.status_code == 404:
        return render_template("404.html"), 404
    if respons.status_code != 200:
        return render_template("fout.html", code=respons.status_code, melding="De API antwoordt niet."), 503

    taak = respons.json()
    vakken = haal_op("/vakken").json()
    taak["vak"] = zoek_vak(vakken, taak["vak_id"])
    taak["te_laat"] = is_te_laat(taak)
    return render_template("taak.html", taak=taak)


@app.route("/vakken/<int:vak_id>")
def vak_detail(vak_id):
    respons = haal_op(f"/vakken/{vak_id}")
    if respons.status_code == 404:
        return render_template("404.html"), 404
    if respons.status_code != 200:
        return render_template("fout.html", code=respons.status_code, melding="De API antwoordt niet."), 503

    vak = respons.json()
    taken = []
    for taak in haal_op("/taken").json():
        if taak["vak_id"] == vak_id:
            taak["te_laat"] = is_te_laat(taak)
            taken.append(taak)
    taken.sort(key=deadline_van)
    return render_template("vak.html", vak=vak, taken=taken)


if __name__ == "__main__":
    app.run(debug=True)
