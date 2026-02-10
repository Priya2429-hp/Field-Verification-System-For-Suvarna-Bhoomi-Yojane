from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

VALID_CROPS = ["vegetables", "fruits", "horticulture"]

@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        name = request.form["name"]
        village = request.form["village"]
        land = float(request.form["land"])
        crop_before = request.form["crop_before"]
        crop_after = request.form["crop_after"]

        conn = sqlite3.connect("sby.db")
        c = conn.cursor()
        c.execute("""
            INSERT INTO farmers
            (name, village, land, crop_before, crop_after, verification, incentive)
            VALUES (?, ?, ?, ?, ?, 'Pending', 'Pending')
        """, (name, village, land, crop_before, crop_after))
        conn.commit()
        conn.close()

        return redirect("/")

    conn = sqlite3.connect("sby.db")
    c = conn.cursor()
    farmers = c.execute("SELECT * FROM farmers").fetchall()
    conn.close()

    return render_template("index.html", farmers=farmers)


@app.route("/verify/<int:id>")
def verify(id):
    conn = sqlite3.connect("sby.db")
    c = conn.cursor()

    farmer = c.execute("""
        SELECT land, crop_after FROM farmers WHERE id=?
    """, (id,)).fetchone()

    land = farmer[0]
    crop_after = farmer[1].lower()

    if land <= 2 and crop_after in VALID_CROPS:
        verification = "Verified"
        incentive = "Approved"
    else:
        verification = "Rejected"
        incentive = "Not Approved"

    c.execute("""
        UPDATE farmers
        SET verification=?, incentive=?
        WHERE id=?
    """, (verification, incentive, id))

    conn.commit()
    conn.close()

    return redirect("/")


if __name__ == "__main__":
    app.run(debug=True)
