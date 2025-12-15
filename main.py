import customtkinter as ctk
import tkinter as tk
from tkinter import messagebox
from commands import *

create_json()

def ekle_buton():
    app = entry_app.get()
    user = entry_user.get()
    pasw = entry_pass.get()

    if app == "" or user == "" or pasw == "":
        messagebox.showerror("Hata", "Tüm alanları doldurmalısın!")
        return

    hesap_ekle(app, user, pasw)
    messagebox.showinfo("Başarılı", "Hesap başarıyla eklendi!")
    entry_app.delete(0,tk.END)
    entry_user.delete(0,tk.END)
    entry_pass.delete(0,tk.END)
    text_output.delete("1.0",tk.END)
    entry_app.focus()

def goster_buton():
    app = entry_app.get()
    acc = hesap_goster(app)

    if acc is None:
        text_output.delete(1.0, tk.END)
        text_output.insert(tk.END, "Hesap bulunamadı.")
    else:
        text_output.delete(1.0, tk.END)
        dec_username = cozulmus(acc["username"],MASTER_KEY)
        dec_pass = cozulmus(acc["password"],MASTER_KEY)
        text_output.insert(tk.END, f"Kullanıcı: {dec_username}\nŞifre: {dec_pass}")

#!Renkler
BG_COLOR = "#1A1A1A"  
FRAME_COLOR = "#2C3E50" 
NEON_GREEN = "#00FFFF" 
NEON_ACCENT = "#1ABC9C" 
TEXT_COLOR = "#ECF0F1" 

#! TKinter bolum
root = ctk.CTk()
root.title("ZEBOLI CENTER|| ŞİFRE YÖNETİM İSTASYONU")

root.geometry("850x550")
root.configure(fg_color=BG_COLOR) 

#Main frame ayarları
main_frame = ctk.CTkFrame(
    root, 
    fg_color=BG_COLOR, 
    border_color=NEON_ACCENT, 
    border_width=3, 
    corner_radius=10
)

main_frame.pack(padx=30, pady=30, fill="both", expand=True)

# --- Başlık ---
title_label = ctk.CTkLabel(
    main_frame, 
    text="// ŞİFRE YÖNETİM İSTASYONU \\\\", 
    font=ctk.CTkFont(family="Arial", size=24, weight="bold"),
    text_color=NEON_GREEN 
)
title_label.pack(pady=(20, 5))

input_frame = ctk.CTkFrame(main_frame, fg_color="transparent")
input_frame.pack(pady=10)

# 1. Uygulama İsmi
label_app = ctk.CTkLabel(input_frame, text="| UYGULAMA ADI:", text_color=TEXT_COLOR)
label_app.grid(row=0, column=0, padx=20, pady=5, sticky="w")
entry_app = ctk.CTkEntry(
    input_frame, 
    width=200, 
    fg_color=BG_COLOR, 
    border_color=NEON_GREEN, 
    border_width=1, 
    text_color=NEON_GREEN
)
entry_app.grid(row=1, column=0, padx=20, pady=(0, 15))


# 2. Kullanıcı Adı
label_user = ctk.CTkLabel(input_frame, text="| KULLANICI ADI:", text_color=TEXT_COLOR)
label_user.grid(row=0, column=1, padx=20, pady=5, sticky="w")
entry_user = ctk.CTkEntry(
    input_frame, 
    width=200, 
    fg_color=BG_COLOR, 
    border_color=NEON_GREEN, 
    border_width=1, 
    text_color=NEON_GREEN
)
entry_user.grid(row=1, column=1, padx=20, pady=(0, 15))

# 3. Şifre
label_pass = ctk.CTkLabel(input_frame, text="| PAROLA:", text_color=TEXT_COLOR)
label_pass.grid(row=0, column=2, padx=20, pady=5, sticky="w")
entry_pass = ctk.CTkEntry(
    input_frame, 
    width=200, 
    #show="*", 
    fg_color=BG_COLOR, 
    border_color=NEON_GREEN, 
    border_width=1, 
    text_color=NEON_GREEN
)
entry_pass.grid(row=1, column=2, padx=20, pady=(0, 15))

# butonlar
button_frame = ctk.CTkFrame(main_frame, fg_color="transparent")
button_frame.pack(pady=15)

# EKLEME Buton
ctk.CTkButton(
    button_frame, 
    text="Yeni Hesap Ekle", 
    command=ekle_buton,
    width=180, 
    height=40, 
    fg_color=NEON_ACCENT, 
    hover_color="#108070", 
    text_color="black", 
    corner_radius=6
).pack(side=tk.LEFT, padx=15)

# Hesap Göster Buton
ctk.CTkButton(
    button_frame, 
    text="HESAP GÖSTER", 
    command=goster_buton,
    width=180, 
    height=40,
    fg_color=NEON_GREEN, 
    hover_color="#00AAAA",
    text_color="black", 
    corner_radius=6
).pack(side=tk.LEFT, padx=15)



text_output = ctk.CTkTextbox(
    main_frame, 
    height=150, 
    width=650,
    fg_color="#0D0D0D", 
    border_color=NEON_ACCENT, 
    border_width=2,
    text_color=NEON_GREEN, 
    font=ctk.CTkFont(family="Consolas", size=12) 
)
text_output.pack(pady=(20, 10))
text_output.insert("0.0", ">>> SİSTEM BAŞLATILDI. VERİ AKIŞI AKTİF. <<\n")
text_output.insert(tk.END, ">>> BAĞLANTI GÜVENLİ: MODÜL 1.2 <<\n")

# Alt bilgi
footer_label = ctk.CTkLabel(
    main_frame, 
    text="VERİ İLETİMİ GÜVENLİ | SİSTEM MODÜLÜ AKTİF", 
    font=ctk.CTkFont(family="Arial", size=12, weight="bold"),
    text_color=NEON_ACCENT
)
footer_label.pack(pady=(5, 15))


root.mainloop()