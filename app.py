from flask import Flask, render_template, request, redirect

app = Flask(__name__)

# "Baza" receptov: slovar, kjer je ključ ID recepta
recepti = {
    1: {
        "ime": "Palačinke",
        "kategorija": "sladica",
        "tezavnost": "lahko",
        "cas": 25,
        "osebe": 4,
        "sestavine": ["moka 200 g", "mleko 400 ml", "jajca 2 kos"],
        "postopek": ["Zmešaj moko in mleko.", "Dodaj jajca in premešaj.", "Peci na vroči ponvi."],
    }
}


@app.route("/", methods=["GET", "POST"])
def index():
    napaka = ""

    if request.method == "POST":
        # 1) preberemo podatke iz obrazca (vse pride kot str!)
        ime = request.form["ime"].strip()
        kategorija = request.form["kategorija"]
        tezavnost = request.form["tezavnost"]
        cas = request.form["cas"]
        osebe = request.form["osebe"]
        sestavine_besedilo = request.form["sestavine"]
        postopek_besedilo = request.form["postopek"]

        # 2) preverimo vnose
        if ime == "" or cas == "" or osebe == "" or sestavine_besedilo.strip() == "":
            napaka = "Izpolni ime, čas priprave, število oseb in sestavine."
        elif int(cas) <= 0 or int(osebe) <= 0:
            napaka = "Čas in število oseb morata biti večja od 0."

        if napaka == "":
            # 3) sestavine: "moka 100 g, mleko 200 ml" -> ["moka 100 g", "mleko 200 ml"]
            sestavine = []
            for s in sestavine_besedilo.split(","):
                s = s.strip()
                if s != "":
                    sestavine.append(s)

            # postopek: vsaka vrstica (\n = newline) je en korak
            postopek = []
            for korak in postopek_besedilo.split("\n"):
                korak = korak.strip()
                if korak != "":
                    postopek.append(korak)

            # 4) Dodamo nov recept v slovar z novim ID-jem
            nov_id = len(recepti) + 1
            recepti[nov_id] = {
                "ime": ime,
                "kategorija": kategorija,
                "tezavnost": tezavnost,
                "cas": int(cas),
                "osebe": int(osebe),
                "sestavine": sestavine,
                "postopek": postopek,
            }

            # preusmeritev, da osvežitev strani ne doda recepta še enkrat
            return redirect("/")

    return render_template("index.html", recepti=recepti, napaka=napaka)


@app.route("/recept/<int:id_recepta>")
def recept(id_recepta):
    if id_recepta not in recepti:
        return "Ta recept ne obstaja."

    return render_template("recept.html", recept=recepti[id_recepta])


if __name__ == "__main__":
    app.run(debug=True)