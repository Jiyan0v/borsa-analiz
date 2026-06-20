import sys
import yfinance as yf
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec
from datetime import datetime, timedelta


def veri_cek(ticker: str, ay: int = 6) -> pd.DataFrame:
    bitis = datetime.today()
    baslangic = bitis - timedelta(days=ay * 30)
    df = yf.download(ticker, start=baslangic, end=bitis, progress=False)
    if df.empty:
        print(f"HATA: '{ticker}' için veri bulunamadı. Sembolü kontrol et.")
        sys.exit(1)
    return df


def hareketli_ortalama(df: pd.DataFrame) -> pd.DataFrame:
    df = df.copy()
    df["MA20"] = df["Close"].rolling(window=20).mean()
    df["MA50"] = df["Close"].rolling(window=50).mean()
    return df


def istatistik_yazdir(ticker: str, df: pd.DataFrame):
    close = df["Close"].squeeze()
    ilk_fiyat = float(close.iloc[0])
    son_fiyat = float(close.iloc[-1])
    degisim = ((son_fiyat - ilk_fiyat) / ilk_fiyat) * 100
    isaret = "▲" if degisim >= 0 else "▼"

    print(f"\n{'='*45}")
    print(f"  {ticker} — Son 6 Aylık Özet")
    print(f"{'='*45}")
    print(f"  Başlangıç fiyatı : {ilk_fiyat:.2f}")
    print(f"  Son fiyat        : {son_fiyat:.2f}")
    print(f"  Değişim          : {isaret} %{abs(degisim):.2f}")
    print(f"  En yüksek        : {df['High'].max().squeeze():.2f}")
    print(f"  En düşük         : {df['Low'].min().squeeze():.2f}")
    print(f"  Ort. kapanış     : {float(close.mean()):.2f}")
    print(f"{'='*45}\n")


def grafik_ciz(ticker: str, df: pd.DataFrame):
    fig = plt.figure(figsize=(13, 8), facecolor="#0f1117")
    gs = gridspec.GridSpec(2, 1, height_ratios=[3, 1], hspace=0.08)

    ax1 = fig.add_subplot(gs[0])
    ax2 = fig.add_subplot(gs[1], sharex=ax1)

    for ax in [ax1, ax2]:
        ax.set_facecolor("#0f1117")
        ax.tick_params(colors="#7a7d8e")
        ax.spines[:].set_color("#2a2d3a")

    close = df["Close"].squeeze()

    ax1.plot(df.index, close, color="#6c63ff", linewidth=1.8, label="Kapanış")
    ax1.plot(df.index, df["MA20"].squeeze(), color="#ff9f43", linewidth=1.2, linestyle="--", label="MA 20")
    ax1.plot(df.index, df["MA50"].squeeze(), color="#51cf66", linewidth=1.2, linestyle="--", label="MA 50")
    ax1.fill_between(df.index, close, close.min(), alpha=0.07, color="#6c63ff")

    ax1.set_ylabel("Fiyat", color="#7a7d8e")
    ax1.legend(facecolor="#1a1d27", edgecolor="#2a2d3a", labelcolor="#e8e9f0", fontsize=9)
    ax1.set_title(f"{ticker} — Fiyat Analizi", color="#e8e9f0", fontsize=14, pad=14)
    plt.setp(ax1.get_xticklabels(), visible=False)

    volume = df["Volume"].squeeze()
    colors = ["#51cf66" if float(close.iloc[i]) >= float(close.iloc[i - 1]) else "#ff6b6b"
              for i in range(len(close))]
    ax2.bar(df.index, volume, color=colors, alpha=0.75, width=1)
    ax2.set_ylabel("Hacim", color="#7a7d8e")

    dosya_adi = f"{ticker}_analiz.png"
    plt.savefig(dosya_adi, dpi=150, bbox_inches="tight", facecolor="#0f1117")
    plt.close()
    print(f"Grafik kaydedildi → {dosya_adi}")


def main():
    if len(sys.argv) < 2:
        print("Kullanım: python analyze.py <TICKER>")
        print("Örnek   : python analyze.py AAPL")
        print("Türkiye : python analyze.py THYAO.IS")
        sys.exit(1)

    ticker = sys.argv[1].upper()
    print(f"{ticker} verisi çekiliyor...")

    df = veri_cek(ticker)
    df = hareketli_ortalama(df)
    istatistik_yazdir(ticker, df)
    grafik_ciz(ticker, df)


if __name__ == "__main__":
    main()
