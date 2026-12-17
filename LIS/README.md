# Longest Increasing Subsequence (LIS)

Program sederhana berbasis terminal untuk mencari panjang dan urutan _subsequence_ naik terpanjang dari deretan bilangan bulat yang dimasukkan pengguna

Saat diminta input, masukkan bilangan bulat yang dipisahkan spasi. Contoh:

```text
Masukkan angka (pisahkan dengan spasi): 10 22 9 33 21 50 41 60
```

## Cara Kerja Singkat

Program menggunakan pendekatan **Dynamic Programming**:

1. Membuat dua daftar: `dp` (diinisialisasi `1`) untuk menyimpan panjang LIS terbaik yang berakhir di tiap indeks, serta `prev` (diinisialisasi `-1`) untuk mencatat indeks elemen sebelumnya
2. Setiap elemen pada indeks `i` dibandingkan dengan elemen sebelumnya pada indeks `j` (`j < i`). Jika `numbers[j] < numbers[i]` dan `dp[j] + 1 > dp[i]`, nilai `dp[i]` dan `prev[i]` diperbarui
3. Indeks dengan nilai `dp` terbesar dipilih sebagai titik akhir, lalu urutan ditelusuri mundur melalui `prev` dan dibalik untuk mendapatkan _subsequence_ LIS

## Output

- **[DP Table]** — menampilkan kolom `Index`, `Number`, `DP Value`, dan `Previous (index)`
- **[Hasil]** — menampilkan daftar angka input, `Panjang LIS`, dan urutan `Subsequence`

Jika input kosong atau mengandung nilai selain bilangan bulat, program akan menampilkan pesan kesalahan
