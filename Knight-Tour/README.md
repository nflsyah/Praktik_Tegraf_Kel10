# Knight's Tour

Program untuk mencari rute langkah kuda catur pada papan berukuran `1x1` hingga `20x20` agar seluruh kotak dikunjungi tepat satu kali. Program mendukung dua jenis tour:

- **Open Tour** — kuda boleh berhenti di kotak mana saja pada langkah terakhir.
- **Closed Tour** — langkah terakhir kuda harus dapat kembali ke kotak awal.

## Cara Kerja Singkat

1. Papan direpresentasikan sebagai daftar tetangga (`buat_tetangga`) sesuai 8 kemungkinan arah gerak huruf L kuda.
2. Pencarian rute menggunakan metode **backtracking** dengan heuristik yang memprioritaskan kotak berpilihan langkah lanjutan paling sedikit, serta pengacakan ringan saat jumlah pilihannya sama
3. Secara default, program menjalankan hingga **200 percobaan** dengan batas **20.000 langkah** per percobaan
4. Validasi otomatis menolak **Closed Tour** pada papan dengan jumlah kotak ganjil karena secara matematis tidak memiliki solusi
5. Pada versi GUI, proses pencarian rute dijalankan di _thread_ terpisah agar tampilan tetap responsif

## Fitur GUI

- Pemilihan ukuran papan (`1` hingga `20` baris dan kolom)
- Pilihan jenis tour (`Open` / `Closed`)
- Klik langsung kotak pada papan untuk menentukan posisi awal
- Sakelar untuk menampilkan atau menyembunyikan **Garis rute** dan **Nomor langkah**
- Kontrol animasi: `Awal`, `Mundur`, `Putar`/`Jeda`, `Maju`, `Akhir`, penggeser langkah, dan pengatur **Kecepatan**
- Pintasan papan ketik: `Panah Kiri` (mundur), `Panah Kanan` (maju), dan `Spasi` (putar/jeda)

## Demo

- Open Tour
  <br>
  <video controls src="Open.mp4" title="<video controls src="Demo_open.webm" title="Title"></video>"></video>

- Closed Tour
  <br>
  <video controls src="Close.mp4" title="<video controls src="Demo_closed.webm" title="Title"></video>"></video>
