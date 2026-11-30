
import random
import sounddevice as sd
from scipy.io.wavfile import write
import speech_recognition as sr
from googletrans import Translator


# 🎯 Kelime sözlüğü
kelimeler = {
    "kolay": ["kedi", "köpek", "elma", "süt", "güneş", "ay"],
    "orta": ["muz", "okul", "arkadaş", "pencere", "sarı"],
    "zor": ["teknoloji", "üniversite", "bilgi", "telaffuz", "hayal gücü"]
}


# ⚙️ Oyun ayarları
translator = Translator()
recognizer = sr.Recognizer()

sample_rate = 44100
sure = 5
maksimum_tur = 10
maksimum_hata = 3


# 🎮 Başlangıç ekranı ve zorluk seçimi
def seviye_sec():
    print("=" * 40)
    print("       🎤 LİNGO VOICE CHALLENGE")
    print("=" * 40)
    print("🌍 İngilizce konuşma oyununa hoş geldin! 🌍")
    print("\nZorluk seviyesini seç lütfen:")
    print("1️⃣ Kolay")
    print("2️⃣ Orta")
    print("3️⃣ Zor")

    secim = input("\nSeçimin: ")

    seviyeler = {
        "1": "kolay",
        "2": "orta",
        "3": "zor"
    }

    if secim in seviyeler:
        return seviyeler[secim]

    print("❌ Geçersiz seçim! Kolay seviye seçildi.")
    return "kolay"


# 🌍 Kelimeyi İngilizceye çevirme
def kelime_cevir(turkce_kelime):
    ceviri = translator.translate(
        turkce_kelime,
        src="tr",
        dest="en"
    )

    return ceviri.text.lower().strip()


# 🎙️ Ses kaydetme
def ses_kaydet():
    print("⏺️ Kayıt başlıyor...")

    kayit = sd.rec(
        int(sure * sample_rate),
        samplerate=sample_rate,
        channels=1
    )

    sd.wait()

    write("ses.wav", sample_rate, kayit)

    print("⏹️ Kayıt tamamlandı!")


# 🧠 Konuşmayı tanıma
def konusmayi_tani():
    with sr.AudioFile("ses.wav") as source:
        audio = recognizer.record(source)

        sonuc = recognizer.recognize_google(
            audio,
            language="en-US"
        )

    return sonuc.lower().strip()


# 🎯 Bir oyun turu
def tur_oyna(seviye):
    turkce_kelime = random.choice(kelimeler[seviye])
    ingilizce_kelime = kelime_cevir(turkce_kelime)

    print("\n" + "_" * 40)
    print(f"🎯 Türkçe kelime: {turkce_kelime}")
    print("📢 Şimdi İngilizcesini söyle!")

    try:
        ses_kaydet()
        cevap = konusmayi_tani()

        print(f"🗣️ Senin söylediğin: {cevap}")
        print(f"✅ Doğru cevap: {ingilizce_kelime}")

        if cevap == ingilizce_kelime:
            print("🎉 DOĞRU!")
            return 10, 0

        print("❌ YANLIŞ!")
        return 0, 1

    except sr.UnknownValueError:
        print("⚠️ Konuşman anlaşılamadı.")
        return 0, 1

    except sr.RequestError:
        print("🌐 Konuşma tanıma servisine bağlanılamadı.")
        return 0, 1

    except Exception as hata:
        print("⚠️ Bir hata oluştu:", hata)
        return 0, 1


# 🏁 Oyun sonu ekranı
def oyun_sonu(puan, hata, tur):
    print("\n" + "=" * 40)
    print("          🏁 OYUN BİTTİ!")
    print("=" * 40)

    print(f"⭐ Toplam puanın: {puan}")
    print(f"❌ Hata sayın: {hata}")
    print(f"🎯 Oynanan tur: {tur}")

    if hata >= maksimum_hata:
        print("💥 3 hata yaptın!")

    elif tur >= maksimum_tur:
        print("🏆 10 turu tamamladın!")

    if puan >= 80:
        print("🔥 MUHTEŞEM! İngilizcen çok iyi!")

    elif puan >= 50:
        print("👏 Harika gidiyorsun!")

    else:
        print("💪 Biraz daha pratik yapabilirsin!")


# 🚀 Ana oyun fonksiyonu
def oyunu_baslat():
    seviye = seviye_sec()

    puan = 0
    hata = 0
    tur = 0

    print("\n🚀 OYUN BAŞLIYOR!")
    print("📢 Türkçe kelimeyi görünce İngilizcesini söyle.")
    print("❤️ 3 hata yaparsan oyun biter!")

    while hata < maksimum_hata and tur < maksimum_tur:
        tur += 1

        print("\n" + "_" * 40)
        print(f"🎯 Tur: {tur}/{maksimum_tur}")

        kazanilan_puan, yapilan_hata = tur_oyna(seviye)

        puan += kazanilan_puan
        hata += yapilan_hata

        print(f"⭐ Puanın: {puan}")
        print(f"❤️ Hata: {hata}/{maksimum_hata}")

    oyun_sonu(puan, hata, tur)


# 🎮 Oyunu çalıştır
if __name__ == "__main__":
    oyunu_baslat()
