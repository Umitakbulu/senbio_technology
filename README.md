# NovaSciences — Pharma Web Sitesi

Gilead Sciences tarzında Python/Flask ile yazılmış kurumsal biyoteknoloji sitesi.

## Kurulum

```bash
pip install -r requirements.txt
python app.py
```

Tarayıcıda aç: http://localhost:5000

## Proje Yapısı

```
pharma_site/
├── app.py                  # Flask uygulaması + veriler
├── requirements.txt
├── templates/
│   └── index.html          # Jinja2 şablonu
└── static/
    ├── css/
    │   └── style.css       # Tüm stiller
    └── js/
        └── main.js         # İnteraktif özellikler
```

## Özellikler

- Sabit navbar (scroll shadow efekti)
- Hero bölümü (animasyonlu molekül görseli)
- İstatistik bandı (4 metrik)
- Terapötik alanlar kartları (Viroloji, Onkoloji, İnflamasyon)
- Pipeline tablosu (faz barlarıyla, filtreli)
- Haberler bölümü
- İletişim formu
- Responsive tasarım
- REST API: `/api/pipeline` ve `/api/news`

## Geliştirme İpuçları

Pipeline verisini `app.py` içindeki `PIPELINE_DATA` listesinden düzenleyebilirsiniz.
Haber içeriklerini `NEWS_DATA` listesinden güncelleyebilirsiniz.
