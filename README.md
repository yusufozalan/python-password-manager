
# Python Şifre Yöneticisi (Masaüstü)

Bu proje, **Python** ve **CustomTkinter** kullanılarak geliştirilmiş basit bir masaüstü şifre yöneticisi uygulamasıdır.  
Kullanıcıdan alınan uygulama adı, kullanıcı adı ve parola bilgileri yerel bir JSON dosyasında şifrelenmiş şekilde saklanır.

> ⚠️ Bu proje **eğitim amaçlıdır**.  
> Kullanılan şifreleme yöntemi gerçek sistemlerde kullanılmaya **uygun değildir**.

---

## 🚀 Özellikler

- CustomTkinter ile oluşturulmuş masaüstü arayüz
- Uygulama adı, kullanıcı adı ve parola kaydı
- Verilerin JSON dosyasında **şifreli** olarak saklanması
- Basit ve anlaşılır kullanıcı arayüzü
- Arayüz ve iş mantığının ayrı dosyalarda tutulması
- Geliştirilmeye açık, sade proje yapısı

---

## 🖥️ Kullanılan Teknolojiler

- Python 3
- CustomTkinter
- Tkinter
- JSON (yerel veri saklama)
- Base64 + XOR (temel şifreleme mantığı)

---

## 📂 Proje Yapısı
│
├── main.py → Arayüz ve kullanıcı etkileşimi
├── commands.py → İş mantığı ve şifreleme fonksiyonları
├── .gitignore
└── README.md

---

## 🔐 Şifreleme Mantığı

Projede, **XOR tabanlı basit bir şifreleme algoritması** kullanılmıştır.

- Metindeki her karakter, sabit bir anahtar ile XOR işlemine tabi tutulur
- Ortaya çıkan sonuç Base64 ile encode edilerek JSON uyumlu hale getirilir
- Çözme işlemi aynı mantığın tersidir

Bu yöntem, **şifreleme mantığını öğrenmek amacıyla** uygulanmıştır.

---

## ▶️ Uygulamayı Çalıştırma

1. Repoyu klonlayın:
   
2. Gerekli kütüphaneyi kurun:
  pip install customtkinter

3. Uygulamayı başlatın:
  python main.py

📌 Kullanım

1. Uygulama adı, kullanıcı adı ve parola bilgilerini girin

2. "Yeni Hesap Ekle" butonu ile bilgileri kaydedin

3. Uygulama adını girip "Hesap Göster" butonuna basarak kayıtlı bilgileri görüntüleyin

