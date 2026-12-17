import queue
import threading

import customtkinter as ctk # pip install customtkinter

from knight_core import cari_tour # ambil fungsi utama

TERANG, GELAP = "#EBECD0", "#739552"
AWAL, KINI = "#F6D55C", "#F4A259"
GARIS, PULANG = "#1F3A93", "#C0392B"


class AplikasiKuda(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title("Knight's Tour")
        self.geometry("1040x700")
        self.minsize(820, 640)

        self.baris, self.kolom, self.awal = 8, 8, (0, 0)
        self.rute, self.jalur, self.langkah = [], [], 0
        self.jalan, self.timer, self.nomor_cari = False, None, 0
        self.hasil = queue.Queue()

        self.grid_columnconfigure(1, weight=1)
        self.grid_rowconfigure(0, weight=1)
        self.buat_panel()
        self.buat_papan()
        self.bind("<Left>", lambda e: self.geser(-1))
        self.bind("<Right>", lambda e: self.geser(1))
        self.bind("<space>", lambda e: self.putar())
        self.atur_ulang()

    # Susun tampilan awal
    def buat_panel(self):
        panel = ctk.CTkFrame(self, width=270)
        panel.grid(row=0, column=0, sticky="ns", padx=(12, 0), pady=12)

        def label(teks):
            ctk.CTkLabel(panel, text=teks, anchor="w").pack(fill="x", padx=16, pady=(10, 2))

        angka = [str(i) for i in range(1, 21)]
        label("Ukuran papan (baris x kolom)")
        wadah = ctk.CTkFrame(panel, fg_color="transparent")
        wadah.pack(fill="x", padx=16)
        self.pilih_baris = ctk.CTkOptionMenu(wadah, values=angka, width=110, command=self.ganti_ukuran)
        self.pilih_kolom = ctk.CTkOptionMenu(wadah, values=angka, width=110, command=self.ganti_ukuran)
        self.pilih_baris.set("8")
        self.pilih_kolom.set("8")
        self.pilih_baris.pack(side="left")
        self.pilih_kolom.pack(side="right")

        label("Jenis tour")
        self.jenis = ctk.CTkSegmentedButton(panel, values=["Open", "Closed"],
                                            command=lambda _: self.atur_ulang())
        self.jenis.set("Open")
        self.jenis.pack(fill="x", padx=16)

        self.info_awal = ctk.CTkLabel(panel, text="", anchor="w")
        self.info_awal.pack(fill="x", padx=16, pady=(10, 2))
        self.tombol_cari = ctk.CTkButton(panel, text="Cari rute", height=38, command=self.cari)
        self.tombol_cari.pack(fill="x", padx=16)

        self.tampil_garis = ctk.CTkSwitch(panel, text="Garis rute", command=self.gambar)
        self.tampil_nomor = ctk.CTkSwitch(panel, text="Nomor langkah", command=self.gambar)
        self.tampil_garis.select()
        self.tampil_nomor.select()
        self.tampil_garis.pack(anchor="w", padx=16, pady=(14, 4))
        self.tampil_nomor.pack(anchor="w", padx=16)

        label("Urutan rute")

        self.teks_rute = ctk.CTkTextbox(panel, width=240, wrap="word")
        self.teks_rute.pack(fill="both", expand=True, padx=16, pady=(0, 16))

    def buat_papan(self):
        kanan = ctk.CTkFrame(self, fg_color="transparent")
        kanan.grid(row=0, column=1, sticky="nsew", padx=12, pady=12)
        self.status = ctk.CTkLabel(kanan, text="", font=("", 15), wraplength=600)
        self.status.pack(fill="x")
        self.kanvas = ctk.CTkCanvas(kanan, highlightthickness=0, bg="#242424")

        bawah = ctk.CTkFrame(kanan)
        bawah.pack(side="bottom", fill="x")
        self.kanvas.pack(fill="both", expand=True, pady=8)
        self.kanvas.bind("<Configure>", lambda e: self.gambar())
        self.kanvas.bind("<Button-1>", self.klik_papan)

        self.geser_langkah = ctk.CTkSlider(bawah, from_=0, to=1, command=self.lompat)
        self.geser_langkah.pack(fill="x", padx=16, pady=(10, 6))
        deret = ctk.CTkFrame(bawah, fg_color="transparent")
        deret.pack(pady=(0, 10))

        def tombol(teks, aksi):
            t = ctk.CTkButton(deret, text=teks, width=90, command=aksi)
            t.pack(side="left", padx=4)
            return t

        tombol("Awal", lambda: self.ke(0))
        tombol("Mundur", lambda: self.geser(-1))
        self.tombol_putar = tombol("Putar", self.putar)
        tombol("Maju", lambda: self.geser(1))
        tombol("Akhir", lambda: self.ke(len(self.jalur) - 1))
        ctk.CTkLabel(deret, text="Kecepatan").pack(side="left", padx=(12, 4))
        self.kecepatan = ctk.CTkSlider(deret, from_=1, to=20, width=110)
        self.kecepatan.set(5)
        self.kecepatan.pack(side="left")

    # Main logic
    def nama(self, kotak):
        return f"{chr(97 + kotak[1])}{self.baris - kotak[0]}"

    def ganti_ukuran(self, _=None):
        self.baris, self.kolom = int(self.pilih_baris.get()), int(self.pilih_kolom.get())
        self.awal = (0, 0)
        self.atur_ulang()

    def atur_ulang(self):
        self.berhenti()
        self.nomor_cari += 1  

        self.rute, self.jalur, self.langkah = [], [], 0
        self.tombol_cari.configure(state="normal")

        self.info_awal.configure(text=f"Posisi awal: {self.nama(self.awal)}")
        self.status.configure(text="Klik kotak untuk memilih posisi awal, lalu tekan Cari rute")
        self.tulis_rute()
        self.geser_langkah.set(0)
        self.gambar()

    def cari(self):
        self.atur_ulang()
        tertutup = self.jenis.get() == "Closed"
        ganjil = self.baris * self.kolom % 2
        if not tertutup and ganjil and sum(self.awal) % 2:
            self.status.configure(text="Mustahil: di papan ganjil, open tour harus mulai dari "
                                       "kotak sewarna dengan pojok kiri atas")
            return
        
        self.tombol_cari.configure(state="disabled")
        self.status.configure(text="Sedang mencari rute...")
        data = (self.nomor_cari, self.baris, self.kolom, self.awal, tertutup)
        threading.Thread(target=self.kerja, args=data, daemon=True).start()
        self.cek_hasil()

    def kerja(self, nomor, baris, kolom, awal, tertutup):
        try:
            self.hasil.put((nomor, cari_tour(baris, kolom, awal, tertutup), None))
        except (ValueError, RuntimeError) as e:
            self.hasil.put((nomor, None, str(e)))

    def cek_hasil(self):
        while not self.hasil.empty():
            nomor, rute, galat = self.hasil.get()

            if nomor != self.nomor_cari:
                continue
            self.tombol_cari.configure(state="normal")
            if galat:
                self.status.configure(text=f"Gagal: {galat}")
                return
            
            self.rute = rute
            self.jalur = rute + [rute[0]] if self.jenis.get() == "Closed" else rute
            self.geser_langkah.configure(to=max(1, len(self.jalur) - 1),
                                         number_of_steps=max(1, len(self.jalur) - 1))
            self.tulis_rute()
            self.ke(0)

            return
        
        if self.tombol_cari.cget("state") == "disabled":
            self.after(100, self.cek_hasil)

    def tulis_rute(self):
        teks = " → ".join(self.nama(k) for k in self.jalur) or "Belum ada rute"
        self.teks_rute.configure(state="normal")
        self.teks_rute.delete("1.0", "end")
        self.teks_rute.insert("1.0", teks)
        self.teks_rute.configure(state="disabled")

    def ke(self, langkah):
        
        if not self.jalur: return
        self.langkah = max(0, min(langkah, len(self.jalur) - 1))
        self.geser_langkah.set(self.langkah)
        pesan = f"Langkah {self.langkah} dari {len(self.jalur) - 1}: kuda di {self.nama(self.jalur[self.langkah])}"

        if self.langkah == len(self.jalur) - 1:
            tertutup = len(self.jalur) > len(self.rute)
            pesan += ". Closed tour selesai, kembali ke awal" if tertutup else " Open tour selesai"
        
        self.status.configure(text=pesan)
        self.gambar()

    def geser(self, arah):
        self.berhenti()
        self.ke(self.langkah + arah)

    def lompat(self, nilai):
        self.berhenti()
        self.ke(round(nilai))

    def putar(self):
        if self.jalan: self.berhenti()
        elif self.jalur:
            if self.langkah == len(self.jalur) - 1:
                self.ke(0)
            self.jalan = True
            self.tombol_putar.configure(text="Jeda")
            self.detak()

    def detak(self):
        
        if self.langkah >= len(self.jalur) - 1:
            self.berhenti()
            return
        
        self.ke(self.langkah + 1)
        self.timer = self.after(int(1000 / self.kecepatan.get()), self.detak)

    def berhenti(self):
        
        if self.timer:
            self.after_cancel(self.timer)
        self.jalan, self.timer = False, None

        if hasattr(self, "tombol_putar"):
            self.tombol_putar.configure(text="Putar")

    # Gambar
    def ukuran(self):
        lebar, tinggi = self.kanvas.winfo_width(), self.kanvas.winfo_height()
        sisi = max(8, min((lebar - 60) / self.kolom, (tinggi - 60) / self.baris))
        return sisi, (lebar - sisi * self.kolom) / 2, (tinggi - sisi * self.baris) / 2

    def klik_papan(self, event):
        sisi, x0, y0 = self.ukuran()
        r, c = int((event.y - y0) // sisi), int((event.x - x0) // sisi)
        if 0 <= r < self.baris and 0 <= c < self.kolom:
            self.awal = (r, c)
            self.atur_ulang()

    def gambar(self):
        k = self.kanvas
        k.delete("all")
        sisi, x0, y0 = self.ukuran()
        tengah = lambda p: (x0 + (p[1] + 0.5) * sisi, y0 + (p[0] + 0.5) * sisi)
        kini = self.jalur[self.langkah] if self.jalur else self.awal

        for r in range(self.baris):
            for c in range(self.kolom):
                warna = KINI if (r, c) == kini else AWAL if (r, c) == self.awal else \
                    TERANG if (r + c) % 2 == 0 else GELAP
                x, y = x0 + c * sisi, y0 + r * sisi
                k.create_rectangle(x, y, x + sisi, y + sisi, fill=warna, outline="")
        for c in range(self.kolom):
            k.create_text(x0 + (c + 0.5) * sisi, y0 + self.baris * sisi + 14, text=chr(97 + c), fill="white")
        for r in range(self.baris):
            k.create_text(x0 - 14, y0 + (r + 0.5) * sisi, text=self.baris - r, fill="white")

        dilalui = self.jalur[:self.langkah + 1]
        if self.tampil_garis.get():
            for i in range(1, len(dilalui)):
                pulang = i == len(self.rute)
                k.create_line(*tengah(dilalui[i - 1]), *tengah(dilalui[i]),
                              fill=PULANG if pulang else GARIS, width=max(1, sisi / 22),
                              arrow="last" if i == self.langkah else "none")
        if self.tampil_nomor.get():
            huruf = ("Arial", -max(6, int(sisi * 0.22)), "bold")
            for i, p in enumerate(dilalui[:len(self.rute)]):
                x, y = x0 + p[1] * sisi, y0 + p[0] * sisi
                k.create_text(x + 3, y + 2, text=i + 1, font=huruf, anchor="nw", fill="black")

        k.create_text(*tengah(kini), text="♞", fill="black", font=("Segoe UI Symbol", -max(8, int(sisi * 0.75))))


if __name__ == "__main__":
    ctk.set_appearance_mode("dark")
    AplikasiKuda().mainloop()