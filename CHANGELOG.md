# Riwayat Versi

## 1.0.0

Versi pertama. Skill disusun dari nol, bukan turunan dari `buat-policy-brief`.

### Bentuk keluaran

Empat unsur baku: kepala `SINTESA HASIL PENGAWASAN (SHP)`, judul, `Ringkasan Eksekutif`, dan
`Rekomendasi Strategis`. Di antara Ringkasan Eksekutif dan Rekomendasi Strategis terdapat bagian
bernomor yang jumlah, judul, dan isinya diturunkan dari bahan, bukan dari template.

Tidak menghasilkan blok tanda tangan, halaman nota dinas, atau blok metadata.

### Prinsip yang ditanam

- Struktur diturunkan dari bahan melalui tiga lapis: inventaris pointer, pembentukan benang, urutan
  sebab-akibat.
- Satu pertanyaan diagnostik menyatukan seluruh bagian. Tidak disamakan dengan pertanyaan kebijakan.
- Alur AREL dengan reasoning wajib, ditambah pengecualian dan batas dari model Toulmin.
- Kalimat deduktif, dengan pengecualian berpagar empat uji untuk narasi mekanisme.
- Bahasa efektif dengan daftar tertutup kata mubazir dan ambang lima per 1000 kata.
- Prinsip verba: afiks menentukan peran subjek, verba intransitif tidak dapat dipasifkan, kelaziman
  bentuk diuji dengan KBBI dan dokumen sejenis.
- Enam aturan isi yang tidak ditawar, termasuk uji program terhadap tujuannya dan kewajiban melaporkan
  bukti yang membalik klaim.

### Berkas

```
SKILL.md                        instruksi utama
PANDUAN.md                      panduan untuk manusia
references/prosa.md             gerbang register, AREL, deduktif, bahasa efektif, transisi, penempatan
references/verba.md             prinsip verba, afiks, ketransitifan, kelaziman bentuk
references/mesin-benang.md      inventaris pointer, pembentukan benang, urutan, aturan tabel
references/bukti-dan-keyakinan.md  tingkat keyakinan, konflik sumber, referensi online
references/mutu-argumen.md      tiga belas penyaring dan contoh kegagalan
references/pola-bahasa.md       daftar pembersihan, pola tingkat bagian, uji pembaca, audit contoh
```

### Yang diuji dan hasilnya

Diuji pada bahan dummy karangan: pengelolaan sarana air minum perdesaan, 14 temuan, 3 kasus pembalik,
5 pernyataan batas. Bahan ini sengaja dipilih karena berbeda dari SHP yang menjadi acuan, untuk menguji
apakah struktur benar-benar turun dari bahan.

Hasil: enam benang, tidak satu pun menyalin kerangka SHP acuan. Dua bab pada SHP acuan hilang sebagai
bab dan isinya masuk sebagai mekanisme di dalam benang, yang menunjukkan mesin bekerja.

Ukuran irama kalimat, dibandingkan dua SHP yang menjadi acuan:

| Berkas | Rata-rata kata/kalimat | >25 kata per 1000 | Mubazir per 1000 |
|---|---|---|---|
| SHP acuan 1 | 17,4 | 11,1 | 8,5 |
| SHP acuan 2 | 19,5 | 13,2 | 7,9 |
| Hasil skill | 20,3 | 13,0 | 3,7 |

### Yang belum diuji

- Bahan nyata, bukan dummy.
- Topik selain sarana publik: pengadaan barang/jasa, dana desa, keuangan daerah.
- Apakah jumlah benang benar-benar bebas bahan. Dua bahan uji menghasilkan lima dan enam benang, dan
  kedekatan angka itu belum dapat dijelaskan.

### Cacat yang ditemukan pada skill sendiri, dan diperbaiki

Ini dicatat karena polanya berulang: **aturan skill tiga kali dilanggar oleh contoh skill itu sendiri.**

1. Contoh prosa memakai "bukan usianya, melainkan", yaitu pola yang dilarang satu berkas sebelumnya.
2. Contoh paragraf mekanisme dibuka dengan penanda panggung lalu menceritakan keadaan normal.
3. Aturan verba yang baru ditulis langsung dilanggar oleh dua kalimat pada berkas yang sama.

Karena itu ditambahkan prosedur audit contoh pada `pola-bahasa.md`, beserta daftar yang tidak ikut
diaudit (butir daftar, idiom, nama resmi). Prosedur ini yang menemukan pelanggaran ketiga.

Cacat lain yang ditemukan saat audit akhir: penyaring mutu argumen tidak memuat reasoning meskipun
reasoning sudah diwajibkan, dan `verba.md` tidak terjangkau dari langkah kerja meski tercantum di
daftar rujukan.

### Rujukan kaidah bahasa yang dipakai

- Badan Pengembangan dan Pembinaan Bahasa, *Seri Penyuluhan Bahasa Indonesia: Bentuk dan Pilihan Kata*,
  Mustakim dkk., 2025, ISBN 978-634-00-2064-9.
- Badan Bahasa, *Seri Penyuluhan Bahasa Indonesia: Kalimat*.
- I D. K. T. A. Laksanti, "Verba Berafiks Me(N)- dan Ber- dalam Bahasa Indonesia", *Deskripsi Bahasa*,
  UGM, 2023.
- "Verba Berpreposisi dalam Bahasa Indonesia", *Diksi*, UNY, DOI 10.21831/diksi.v12i2.5268.
- KBBI sebagai acuan kelaziman dan contoh pemakaian.

Rujukan yang ditolak karena bukan sumber kaidah: portal berita, blog pengajaran bahasa, dan situs
belajar daring.
