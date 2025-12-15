from flask import Flask, render_template, request
import pickle
import csv
import os

app = Flask(__name__)

# =========================
# LOAD MODEL
# =========================
with open("model/model.pkl", "rb") as file:
    model = pickle.load(file)

# =========================
# FUNGSI TIPS
# =========================
def get_tips(result):
    if result == "Buruk":
        return [
            "Kurangi penggunaan HP minimal 1 jam sebelum tidur",
            "Aktifkan mode senyap atau Do Not Disturb",
            "Hindari notifikasi malam hari",
            "Tidur dan bangun pada jam yang sama"
        ]
    elif result == "Cukup":
        return [
            "Kurangi screen time malam hari",
            "Matikan notifikasi tidak penting",
            "Biasakan tidur lebih awal"
        ]
    elif result == "Baik":
        return [
            "Pertahankan pola tidur yang baik",
            "Batasi penggunaan HP sebelum tidur"
        ]
    return []

# =========================
# CONFIDENCE
# =========================
def get_confidence(result):
    return {"Baik": 85, "Cukup": 70, "Buruk": 90}.get(result, 0)

# =========================
# SIMPAN HASIL PREDIKSI
# =========================
def save_prediction(data, result):
    os.makedirs("data", exist_ok=True)
    file_path = "data/prediction_log.csv"

    file_exists = os.path.isfile(file_path)

    with open(file_path, "a", newline="") as f:
        writer = csv.writer(f)
        if not file_exists:
            writer.writerow([
                "screen_time",
                "screen_malam",
                "notif_malam",
                "jam_tidur",
                "cek_hp",
                "prediksi"
            ])
        writer.writerow(data + [result])

# =========================
# ROUTE UTAMA
# =========================
@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    tips = []
    confidence = 0

    if request.method == "POST":
        data = [
            float(request.form["screen"]),
            float(request.form["malam"]),
            int(request.form["notif"]),
            int(request.form["jam"]),
            int(request.form["cek"])
        ]

        # Prediksi
        result = model.predict([data])[0]

        # Simpan hasil prediksi
        save_prediction(data, result)

        # Tips & confidence
        tips = get_tips(result)
        confidence = get_confidence(result)

    return render_template(
        "index.html",
        result=result,
        tips=tips,
        confidence=confidence
    )

# =========================
# RUN APP
# =========================
if __name__ == "__main__":
    app.run(debug=True)
