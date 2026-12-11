# Planner – opdracht 3a (eenvoudige versie)
Flask-site die mijn taken toont uit mijn db.json op kdg-json-server.

Starten: `pip install flask requests` en daarna `python app.py`, open http://127.0.0.1:5000

Pagina's: `/` alle taken op deadline · `/taken/<id>` één taak · `/vakken/<id>` taken van één vak.
Te late taken (deadline voorbij, niet klaar) zijn rood. Een onbestaand id geeft de 404-pagina.
