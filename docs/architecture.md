# JAX AI — Software Architecture

## 1. Projenin Amacı

JAX AI; sesli iletişim kurabilen, yerel yapay zekâ kullanan,
bilgisayar komutlarını çalıştırabilen ve ileride Raspberry Pi
üzerinde fiziksel bir asistana dönüştürülebilen modüler bir
masaüstü yapay zekâ sistemidir.

## 2. Ana Sistem Akışı

Kullanıcı
↓
Grafik Arayüz veya Mikrofon
↓
Komut Yönlendirici
↓
Yerel Yetenek veya Yapay Zekâ
↓
Metin veya Sesli Yanıt

## 3. Ana Modüller

### GUI
Kullanıcıyla yazılı iletişimi sağlar.

### Core
JAX'ın temel çalışma mantığını yönetir.

### Router
Gelen mesajın bir yerel komut mu yoksa yapay zekâ sorusu mu
olduğunu belirler.

### Chat
Ollama ve Qwen modeliyle iletişim kurar.

### Memory
Konuşma geçmişini saklar ve geri yükler.

### Skills
Saat gösterme, uygulama açma ve sistem komutları gibi görevleri
yerine getirir.

### Voice
Konuşmayı yazıya ve yazıyı sese dönüştürür.

### Vision
Kamera görüntülerini işler.

### Hardware
LED, servo motor ve Raspberry Pi GPIO bileşenlerini yönetir.

## 4. Mevcut Proje Yapısı

```text
JAX-AI/
├── main.py
├── gui.py
├── config.py
├── requirements.txt
├── core/
│   ├── chat.py
│   ├── memory.py
│   └── router.py
├── skills/
│   ├── desktop.py
│   └── time.py
├── data/
├── assets/
├── docs/
└── tests/