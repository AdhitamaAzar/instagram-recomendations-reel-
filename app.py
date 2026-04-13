# ============================================================
#  app.py — Sistem Rekomendasi TEMA Konten Reels Instagram
#  Tujuan : Rekomendasikan tema (Food/Travel/Tech/Fashion/
#           Art/Music/Fitness) berdasarkan kebiasaan Reels
#  Cara jalankan:
#    pip install flask pandas numpy scikit-learn
#    python app.py  →  buka localhost:8080
# ============================================================

from flask import Flask, render_template, request, jsonify
import math

app = Flask(__name__)


# ── SCORING ENGINE ───────────────────────────────────────────
# Sistem rekomendasi berbasis aturan logis yang diambil dari
# pola dataset. Setiap tema mendapat skor dari kombinasi fitur
# yang paling relevan dengan tema tersebut.

def rekomendasikan_tema(data):
    # Baca semua input user
    time_reels     = float(data.get('time_reels', 30))
    reels_watched  = float(data.get('reels_watched', 40))
    time_explore   = float(data.get('time_explore', 15))
    time_feed      = float(data.get('time_feed', 20))
    likes          = float(data.get('likes_day', 20))
    comments       = float(data.get('comments_day', 5))
    posts          = float(data.get('posts_week', 2))
    stories        = float(data.get('stories_viewed', 20))
    sessions       = float(data.get('sessions', 5))
    exercise       = float(data.get('exercise', 3))
    books          = float(data.get('books', 5))
    hobbies        = float(data.get('hobbies', 3))
    happiness      = float(data.get('happiness', 7))
    stress         = float(data.get('stress', 10))
    social         = float(data.get('social_events', 3))
    sleep          = float(data.get('sleep_hours', 7))
    employment     = str(data.get('employment_status', 'Student'))
    income         = str(data.get('income_level', 'Middle'))

    # ── SCORING TIAP TEMA ────────────────────────────────────
    # Logika: semakin relevan fitur dengan tema, semakin tinggi skor

    skor = {}

    # 🍕 FOOD — orang yang suka like & komentar konten kuliner,
    #            bahagia, sering scroll feed
    skor['Food'] = (
        likes      * 0.40 +
        comments   * 0.60 +
        time_reels * 0.30 +
        happiness  * 2.50 -
        stress     * 0.40 +
        sessions   * 0.50
    )

    # ✈️ TRAVEL — sering explore konten baru, banyak hobi,
    #             sosial aktif, suka baca
    skor['Travel'] = (
        time_explore * 0.90 +
        hobbies      * 3.50 +
        social       * 2.50 +
        happiness    * 1.80 +
        books        * 0.80 +
        reels_watched* 0.15
    )

    # 💻 TECH — banyak baca, banyak hobi intelektual,
    #           pelajar atau berpenghasilan menengah ke atas
    skor['Tech'] = (
        books      * 2.80 +
        hobbies    * 2.20 +
        time_explore * 0.60 +
        reels_watched * 0.12 +
        (12 if employment == 'Student' else 0) +
        (8  if income in ['Middle', 'Upper-middle', 'High'] else 0)
    )

    # 👗 FASHION — sering posting, banyak like, sosial tinggi,
    #              bahagia, sering nonton Reels visual
    skor['Fashion'] = (
        posts      * 3.50 +
        likes      * 0.55 +
        time_reels * 0.35 +
        social     * 1.80 +
        happiness  * 1.80 -
        stress     * 0.25
    )

    # 🎨 ART — banyak hobi kreatif, banyak baca, sering
    #          berkomentar dan membuat konten
    skor['Art'] = (
        hobbies    * 4.50 +
        books      * 1.80 +
        posts      * 2.20 +
        comments   * 0.90 +
        happiness  * 1.20
    )

    # 🎵 MUSIC — kebahagiaan tinggi, aktif sosial,
    #            sering lihat stories teman
    skor['Music'] = (
        happiness  * 4.20 +
        social     * 2.20 +
        stories    * 0.35 +
        likes      * 0.25 -
        stress     * 0.45
    )

    # 💪 FITNESS — rajin olahraga, tidur cukup,
    #             stres rendah, gaya hidup sehat
    skor['Fitness'] = (
        exercise   * 5.50 +
        sleep      * 3.20 +
        happiness  * 1.60 -
        stress     * 0.90 +
        reels_watched * 0.08
    )

    # ── KONVERSI SKOR KE PROBABILITAS (Softmax) ─────────────
    # Softmax membuat distribusi probabilitas yang tajam —
    # tema terbaik mendapat probabilitas jauh lebih tinggi

    min_skor = min(skor.values())
    skor_pos  = {k: v - min_skor + 0.01 for k, v in skor.items()}

    # Softmax dengan temperature 0.15 → distribusi lebih tajam
    T = 0.15
    total_skor = sum(skor_pos.values()) or 1
    skor_norm  = {k: v / total_skor for k, v in skor_pos.items()}

    exp_vals  = {k: math.exp(v / T) for k, v in skor_norm.items()}
    exp_total = sum(exp_vals.values())
    proba     = {k: round(v / exp_total * 100, 1) for k, v in exp_vals.items()}

    tema_utama = max(proba, key=proba.get)
    confidence = proba[tema_utama]
    top3       = sorted(proba.items(), key=lambda x: x[1], reverse=True)[:3]

    return tema_utama, confidence, proba, top3


# ── ROUTES ───────────────────────────────────────────────────

@app.route('/')
def index():
    return render_template('index.html')


@app.route('/predict', methods=['POST'])
def predict():
    try:
        data = request.get_json()
        tema_utama, confidence, semua_tema, top3 = rekomendasikan_tema(data)

        return jsonify({
            'success':    True,
            'tema_utama': tema_utama,
            'confidence': confidence,
            'semua_tema': semua_tema,
            'top3':       top3,
        })

    except Exception as e:
        return jsonify({'success': False, 'error': str(e)}), 500


if __name__ == '__main__':
    app.run(debug=True, port=8080)
