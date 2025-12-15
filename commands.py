##* Kendim sıfırdan json kodu yazmaya çalışıyorum
import base64
import json
import os
MASTER_KEY = "Lm94#P2!vG7@qZr18$kT3xB9?fN6wC4"
yeni_dosya = "data.json"


def create_json():
    if not os.path.exists(yeni_dosya):
        with open(yeni_dosya, "w", encoding="utf-8") as f:
            json.dump({"hesaplar": []}, f)



def hesap_ekle(uygulama, username, pasw):

    with open(yeni_dosya, "r",encoding="utf-8")as f:
        data = json.load(f) 

    enc_username = sifrele(username,MASTER_KEY)
    enc_pass = sifrele(pasw,MASTER_KEY)
    new_acc = {
    "app" : uygulama,
    "username": enc_username,
    "password": enc_pass
    }

    data["hesaplar"].append(new_acc) #! hesaplar keyinin value değeri olan diziyi aldım bu bir sözlük dizisi en sonuna yeni dict ekledim

    with open(yeni_dosya, "w",encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=4) #! data sözlüğünün tamaımın tekrardan sıfırdan yazdırdım json dosyasına
        #print("Ekleme işlemi başarılı şekilde tamamlandı")

def hesap_goster(app):

    with open(yeni_dosya, "r", encoding="utf-8") as f:
        data = json.load(f)

        requested_acc = None
        
        for acc in data["hesaplar"]: #! acc bir sozluk oluyor burda dizinin icindeki sozlukler
            if(acc["app"] == app):
                requested_acc = acc
                break
        if(requested_acc is None):
            return
        
        return requested_acc
  
def sifrele(metin , anahtar):
    metin_bytes = metin.encode()
    key_bytes = anahtar.encode()
    sonuc = bytearray()

    for i in range(len(metin_bytes)):
        sonuc.append(metin_bytes[i]^key_bytes[i%len(key_bytes)])

    return base64.b64encode(sonuc).decode()

def cozulmus(metin, anahtar):
    metin_bytes = base64.b64decode(metin)
    key_bytes = anahtar.encode()
    sonuc = bytearray()

    for i in range(len(metin_bytes)):
        sonuc.append(metin_bytes[i] ^ key_bytes[i % len(key_bytes)])

    return sonuc.decode()
    





