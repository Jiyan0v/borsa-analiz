# 📈 Borsa Analiz Aracı

Yahoo Finance'den gerçek zamanlı hisse senedi verisi çekip analiz eden ve görsel grafik üreten bir Python aracı.

## Ne Yapar?

Komut satırından bir hisse sembolü giriyorsunuz, araç o hissenin son 6 aylık:
- Kapanış fiyatı hareketini
- 20 ve 50 günlük hareketli ortalamalarını
- Günlük işlem hacmini

...tek bir grafik olarak PNG dosyasına kaydediyor. Aynı zamanda terminale özet istatistikler yazdırıyor.

## Kurulum

```bash
pip install -r requirements.txt
```

## Kullanım

```bash
# ABD hisseleri
python analyze.py AAPL    # Apple
python analyze.py TSLA    # Tesla
python analyze.py MSFT    # Microsoft

# Türkiye hisseleri
python analyze.py THYAO.IS   # Türk Hava Yolları
python analyze.py GARAN.IS   # Garanti Bankası
```

## Örnek Çıktı

```
=============================================
  AAPL — Son 6 Aylık Özet
=============================================
  Başlangıç fiyatı : 182.31
  Son fiyat        : 201.44
  Değişim          : ▲ %10.49
  En yüksek        : 207.90
  En düşük         : 164.08
  Ort. kapanış     : 188.72
=============================================

Grafik kaydedildi → AAPL_analiz.png
```

## Grafik İçeriği

- **Mor çizgi** — günlük kapanış fiyatı
- **Turuncu kesikli** — 20 günlük hareketli ortalama (kısa vadeli trend)
- **Yeşil kesikli** — 50 günlük hareketli ortalama (uzun vadeli trend)
- **Alt panel** — yeşil = yükselen gün, kırmızı = düşen gün hacmi

## Kullanılan Kütüphaneler

| Kütüphane | Amaç |
|-----------|------|
| yfinance | Yahoo Finance'den veri çekme |
| pandas | Veri işleme ve hareketli ortalama |
| matplotlib | Grafik oluşturma |
