import yfinance as yf
import requests
import time

# XAUUSD için Yahoo Finance sembolü 'GC=F' (Vadeli) veya 'XAUUSD=X' (Spot)
SYMBOL = "GC=F" 
TELEGRAM_TOKEN = "8886373021:AAEhG_mP2I7PGIchw1nAjjXXuMw4BcEnByk"
CHAT_ID = "5811140585"

def send_telegram_msg(message):
    url = f"https://api.telegram.org/bot{TELEGRAM_TOKEN}/sendMessage?chat_id={CHAT_ID}&text={message}"
    requests.get(url)

def check_crt():
    # Forex verisi çekiyoruz
    df = yf.download(SYMBOL, period="5d", interval="4h")
    df.columns = df.columns.get_level_values(0)
    
    # En son kapanmış olan tam mumun verilerini al
    # .iloc[-2] bir önceki mumu temsil eder, yani 4 saatlik periyotta kapanışı kesinleşmiş olan son mum.
    prev_high = float(df['High'].iloc[-2])
    prev_low = float(df['Low'].iloc[-2])
    last_close = float(df['Close'].iloc[-2])
    
    print(f"Kontrol Ediliyor: {SYMBOL} | Kapanış: {last_close:.2f} | Seviyeler: {prev_low:.2f} - {prev_high:.2f}")

    # Sinyal Mantığı: Kapanış, bir önceki mumun High veya Low seviyesinin dışına taştı mı?
    if last_close > prev_high:
        msg = (f"🚀 BOĞA CRT ({SYMBOL}):\n"
               f"──────────────────\n"
               f"✅ Kapanış: {last_close:.2f}\n"
               f"🎯 Direnç: {prev_high:.2f}\n"
               f"📈 Fiyat direnci yukarı kırdı, long fırsatı olabilir.")
        send_telegram_msg(msg)
        print(msg) # Terminalde de görelim
    elif last_close < prev_low:
        msg = (f"📉 AYI CRT ({SYMBOL}):\n"
               f"──────────────────\n"
               f"✅ Kapanış: {last_close:.2f}\n"
               f"🎯 Destek: {prev_low:.2f}\n"
               f"📉 Fiyat desteği aşağı kırdı, short fırsatı olabilir.")
        send_telegram_msg(msg)
        print(msg) # Terminalde de görelim

while True:
    try:
        print(f"[{time.strftime('%H:%M:%S')}] Piyasalar taranıyor...") # Bunu ekle
        check_crt()
    except Exception as e:
        print(f"Hata: {e}")
    
    time.sleep(900)