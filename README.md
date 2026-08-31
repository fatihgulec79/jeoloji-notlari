# Jeoloji Notları

[![CI](https://github.com/fatihgulec79/jeoloji-notlari/actions/workflows/python-ci.yml/badge.svg)](https://github.com/fatihgulec79/jeoloji-notlari/actions/workflows/python-ci.yml)

Bu depo, jeolojiyle ilgili notlar, örnek veri ve basit analiz araçları için başlangıç noktasıdır.

İçindekiler

- data/: Örnek veri dosyaları (coğrafi koordinatlar, yükseklik, kaya türü vb.)
- scripts/: Veri analiz ve görselleştirme örnekleri
- docs/: Kullanım kılavuzu ve katkı yönergeleri

Hızlı Başlangıç

1. Repoyu klonlayın:
   git clone https://github.com/fatihgulec79/jeoloji-notlari.git
2. Sanal ortam oluşturun ve bağımlılıkları yükleyin:
   python3 -m venv venv
   source venv/bin/activate
   pip install -r requirements.txt
3. Örnek analizi çalıştırın:
   python3 scripts/analyze_readings.py

Testler

Pytest ile basit bir test eklendi. Testleri çalıştırmak için:

   pytest

Katkıda bulunma

- Yeni konu eklemek, veri paylaşmak veya hata düzeltmeleri için issue açın.
- Değişiklikler için yeni bir branch oluşturup pull request gönderin.

Lisans

Bu proje MIT lisansı ile korunmaktadır. LICENSE dosyasına bakın.
