from flask import Flask, render_template, jsonify

app = Flask(__name__)

PIPELINE_DATA = [
    {"name": "NVS-4721", "indication": "HIV", "phase": 4, "status": "Onaylı", "area": "viroloji"},
    {"name": "NVS-8830", "indication": "Hepatit C", "phase": 4, "status": "Onaylı", "area": "viroloji"},
    {"name": "NVS-1102", "indication": "Akciğer Kanseri", "phase": 3, "status": "Faz 3", "area": "onkoloji"},
    {"name": "NVS-2290", "indication": "Romatoid Artrit", "phase": 2, "status": "Faz 2", "area": "inflamasyon"},
    {"name": "NVS-0560", "indication": "Meme Kanseri", "phase": 1, "status": "Faz 1", "area": "onkoloji"},
    {"name": "NVS-3310", "indication": "Hepatit B", "phase": 2, "status": "Faz 2", "area": "viroloji"},
]

NEWS_DATA = [
    {
        "date": "Nisan 2026",
        "title": "Faz 3 akciğer kanseri çalışması olumlu sonuçlara ulaştı",
        "summary": "NVS-1102, tedavi görmemiş metastatik akciğer kanserinde kemoterapiye üstünlük gösterdi.",
        "tag": "Klinik"
    },
    {
        "date": "Mart 2026",
        "title": "HIV'de yeni uzun etkili formülasyon FDA onayı aldı",
        "summary": "Yıllık tek doz enjeksiyonla HIV-1'e karşı tam baskılama sağlayan NVS-4721 onaylandı.",
        "tag": "Onay"
    },
    {
        "date": "Şubat 2026",
        "title": "NovaSciences İstanbul ofisi en iyi işyeri seçildi",
        "summary": "Çalışan memnuniyeti ve inovasyon kültüründeki üstün performansımız tescillendi.",
        "tag": "Kurumsal"
    },
]

STATS = [
    {"value": "35+", "label": "Ülkede Faaliyet"},
    {"value": "12", "label": "Faz 3 Çalışma"},
    {"value": "8.4B$", "label": "Yıllık AR-GE Yatırımı"},
    {"value": "500+", "label": "Patent"},
]

@app.route("/")
def index():
    return render_template("index.html", pipeline=PIPELINE_DATA, news=NEWS_DATA, stats=STATS)

@app.route("/api/pipeline")
def api_pipeline():
    return jsonify(PIPELINE_DATA)

@app.route("/api/news")
def api_news():
    return jsonify(NEWS_DATA)

if __name__ == "__main__":
    app.run(debug=True, port=5000)
