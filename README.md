# -ngilizce-Oyunu
# Lingo Voice Challenge

## Proje Hakkında

Lingo Voice Challenge, kullanıcıların İngilizce kelime bilgilerini ve telaffuz becerilerini geliştirmelerine yardımcı olan ses tabanlı bir kelime oyunudur.

Oyunda kullanıcıya Türkçe bir kelime gösterilir. Kullanıcı bu kelimenin İngilizcesini sesli olarak söyler. Program, kullanıcının sesini kaydeder, konuşmayı metne dönüştürür ve cevabın doğruluğunu kontrol eder.

## Projenin Amacı

- İngilizce kelime bilgisini geliştirmek.
- İngilizce telaffuz pratiği yapmak.
- Dinleme ve konuşma becerilerini desteklemek.
- Eğlenerek İngilizce öğrenmeyi sağlamak.

## Oyunun Özellikleri

- 3 farklı zorluk seviyesi: Kolay, Orta ve Zor.
- Türkçe kelimeleri İngilizceye çevirme.
- Kullanıcının sesini 5 saniye boyunca kaydetme.
- Konuşmayı metne dönüştürme.
- Her doğru cevap için 10 puan kazanma.
- 3 hata yapıldığında oyunun sona ermesi.
- En fazla 10 tur oynanabilmesi.
- Oyun sonunda puan ve hata sayısının gösterilmesi.

## Zorluk Seviyeleri

| Seviye | Kelime Örnekleri |
|---|---|
| Kolay | Kedi, köpek, elma, süt, güneş, ay |
| Orta | Muz, okul, arkadaş, pencere, sarı |
| Zor | Teknoloji, üniversite, bilgi, telaffuz, hayal gücü |

## Kullanılan Teknolojiler

- Python: Oyunun temel programlama dili.
- Random: Rastgele kelime seçimi.
- SoundDevice: Mikrofon aracılığıyla ses kaydı.
- SciPy: Ses kayıtlarını WAV formatında kaydetme.
- SpeechRecognition: Konuşmayı metne dönüştürme.
- Google Translate (googletrans): Türkçe kelimeleri İngilizceye çevirme.

## Gerekli Kütüphaneler

Projeyi çalıştırmadan önce aşağıdaki kütüphaneler yüklenmelidir:

```bash
pip install sounddevice
pip install scipy
pip install SpeechRecognition
pip install googletrans==4.0.0-rc1
pip install PyAudio
```

## Nasıl Çalıştırılır?

1. Proje dosyalarını bilgisayarınıza indirin.
2. Python'un kurulu olduğundan emin olun.
3. Gerekli kütüphaneleri yükleyin.
4. Mikrofonunuzun çalıştığını kontrol edin.
5. Python dosyasını çalıştırın:

```bash
python main.py
```

6. Zorluk seviyenizi seçin.
7. Ekranda çıkan Türkçe kelimenin İngilizcesini sesli söyleyin.
8. Puanınızı artırarak oyunu tamamlayın.

## Puanlama Sistemi

- Doğru cevap: 10 puan.
- Yanlış cevap: 0 puan ve 1 hata.
- 3 hata: Oyun sona erer.
- 10 tur: Oyun tamamlanır.

## Önemli Notlar

- Ses kaydı yapabilmek için mikrofon izni gereklidir.
- Konuşma tanıma ve çeviri özellikleri internet bağlantısı gerektirir.
- Kelimelerin doğru tanınması için net konuşulması önerilir.
- Ses kayıtları `ses.wav` dosyasına kaydedilir.

## Gelecekte Eklenebilecek Özellikler

- Günlük kelime yarışmaları.
- Liderlik tablosu.
- Kullanıcıya özel puan kaydı.
- Daha fazla kelime ve zorluk seviyesi.
- Telaffuz için geri bildirim sistemi.

## Sonuç

Lingo Voice Challenge, İngilizce öğrenmeyi daha eğlenceli ve etkileşimli hâle getirmek için geliştirilmiş bir sesli kelime oyunudur.

**Learn English, Speak with Confidence!**
