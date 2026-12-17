import random

GERAKAN = [(-2, -1), (-2, 1), (-1, -2), (-1, 2), (1, -2), (1, 2), (2, -1), (2, 1)]


def buat_tetangga(baris, kolom):
    return {(r, c): [(r + dr, c + dc) for dr, dc in GERAKAN
                     if 0 <= r + dr < baris and 0 <= c + dc < kolom]
            for r in range(baris) for c in range(kolom)}


def _cari(tetangga, awal, tertutup, batas):
    total = len(tetangga)
    rute, dikunjungi = [awal], {awal}

    def kandidat(kotak):
        pilihan = [t for t in tetangga[kotak] if t not in dikunjungi]
        pilihan.sort(key=lambda t: (sum(u not in dikunjungi for u in tetangga[t]),
                                    random.random()))
        return iter(pilihan)

    tumpukan = [kandidat(awal)]
    langkah = 0
    while tumpukan:
        if len(rute) == total:
            if not tertutup or awal in tetangga[rute[-1]]:
                return rute, False
            berikut = None
        elif tertutup and all(t in dikunjungi for t in tetangga[awal]):
            berikut = None
        else:
            berikut = next(tumpukan[-1], None)

        if berikut is None:
            tumpukan.pop()
            dikunjungi.discard(rute.pop())
            continue

        langkah += 1
        if langkah > batas:
            return None, True
        rute.append(berikut)
        dikunjungi.add(berikut)
        tumpukan.append(kandidat(berikut))
    return None, False


def cari_tour(baris=8, kolom=8, awal=(0, 0), tertutup=False,
              percobaan=200, batas=20000):
    if not (1 <= baris <= 20 and 1 <= kolom <= 20):
        raise ValueError("Ukuran papan harus 1 sampai 20.")
    if not (0 <= awal[0] < baris and 0 <= awal[1] < kolom):
        raise ValueError("Posisi awal di luar papan.")
    if tertutup and baris * kolom % 2:
        raise ValueError("Closed tour mustahil jika jumlah kotak ganjil.")

    tetangga = buat_tetangga(baris, kolom)
    mulai = (0, 0) if tertutup else awal

    for _ in range(percobaan):
        rute, kena_batas = _cari(tetangga, mulai, tertutup, batas)
        if rute:
            i = rute.index(awal)
            return rute[i:] + rute[:i]
        if not kena_batas:
            raise ValueError("Tidak ada rute untuk papan/posisi ini.")
    raise RuntimeError("Rute belum ditemukan, coba jalankan lagi.")


def tampilkan(rute, baris, kolom):
    papan = [[0] * kolom for _ in range(baris)]
    for nomor, (r, c) in enumerate(rute, 1):
        papan[r][c] = nomor
    print("    " + "".join(f"{chr(97 + c):>4}" for c in range(kolom)))
    for r in range(baris):
        print(f"{baris - r:>3} " + "".join(f"{n:>4}" for n in papan[r]))


def main():
    while True:
        try:
            teks = input("\nUkuran papan (baris kolom), tekan Enter untuk 8x8: ").split() or ["8", "8"]
            baris, kolom = map(int, teks)
            pos = input("Posisi awal, misal a8 [pojok kiri atas]: ").strip().lower()
            pos = pos or f"a{baris}"
            awal = (baris - int(pos[1:]), ord(pos[0]) - 97)
            tertutup = input("Jenis: (o)pen / (c)losed [o]: ").strip().lower() == "c"
            rute = cari_tour(baris, kolom, awal, tertutup)
            tampilkan(rute, baris, kolom)
            print("Rute:", " -> ".join(f"{chr(97 + c)}{baris - r}" for r, c in rute))
        except (ValueError, RuntimeError, IndexError) as e:
            print("Gagal:", e)
        if input("Coba lagi? (y/n): ").strip().lower() != "y":
            break


if __name__ == "__main__":
    main()