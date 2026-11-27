# Riwayat Versi

## 1.0.2

Melengkapi cakupan pola bahasa dan memisahkan ketergantungan pada skill humanizer.

### Enam pola lanjutan

Cakupan sebelumnya dibandingkan dengan skill humanizer dan ditemukan enam sub-pola yang belum
terdokumentasi. Semuanya khas Indonesia, bukan terjemahan daftar berbahasa Inggris:

- Pola 20, kontras yang dilemahkan: "bukan berarti", "bukan lantas", "bukan serta-merta".
- Pola 21, sisa obrolan: "Berikut adalah", "Semoga membantu", "Dapat kami sampaikan".
- Pola 22, kewenangan pinjaman: "para ahli", "sejumlah pengamat", "berbagai kajian".
- Pola 23, ucapan yang terdengar dalam: "pada hakikatnya", "sesungguhnya".
- Pola 24, tempelan penafsiran: "mencerminkan bahwa", "yang menunjukkan bahwa" sebagai ekor.
- Pola 25, judul bagian diulang pada kalimat pertama.

Jumlah pola menjadi 25. Daftar periksa akhir menjadi 18 butir.

### Pola 25 diperhalus setelah diuji

Uji otomatis pada kedua naskah menemukan tiga benang yang kalimat pertamanya mengulang judul.
Setelah diperiksa, ketiganya bukan pengulangan: kalimat itu mengulang klaim sekaligus membawa
angka yang tidak ada di judul. Aturan diperhalus untuk membedakan pengulangan telanjang dari klaim
yang dibuktikan pada kalimat yang sama. Ujinya: apakah kalimat pertama memuat angka, nama, atau
fakta yang tidak ada di judul.

### Satu perbaikan pada naskah uji

Pola 24 ditemukan pada naskah uji iterasi 4: "sarana yang dibangun 2024 juga termasuk yang gagal,
yang menunjukkan bahwa kesegaran konstruksi tidak menggantikan perawatan berulang". Fakta dan
tafsir dipisahkan menjadi dua kalimat.

### Hubungan dengan humanizer

Setelah versi ini, skill tidak bergantung pada humanizer untuk apa pun. Humanizer tetap dapat
dipakai terpisah, tetapi tidak pada naskah SHP: dua polanya, §9 dan §23, memerintahkan memangkas
lindung nilai dan pernyataan batas pengetahuan, sedangkan pada SHP keduanya adalah isi.

### Hasil uji

| Ukuran | Iterasi 4 | Uji 2 | Acuan |
|---|---|---|---|
| Rata-rata kata/kalimat | 20,2 | 19,5 | 17,4 dan 19,5 |
| >25 kata per 1000 | 13,0 | 10,9 | 11,1 dan 13,2 |
| >35 kata per 1000 | 2,9 | 3,4 | 3,1 dan 5,8 |
| Mubazir per 1000 | 3,7 | 2,5 | 8,5 dan 7,9 |

## 1.0.1

Perbaikan dari uji pada bahan kedua: bantuan sosial, 32 temuan, berbentuk matriks.

### Penjaga prosa terpotong

Temuan uji: bahan naratif menghasilkan 20,4 kata per kalimat, sedangkan bahan matriks 32 temuan
menghasilkan 17,6 dengan 8,2 kalimat panjang per 1000 kata, di bawah kedua dokumen acuan. Bentuk
bahan menular ke naskah meski tidak pernah diperintahkan.

Ditambahkan ambang terukur pada `references/prosa.md`: rata-rata kata per kalimat minimal 17,
kalimat di atas 25 kata minimal 10 per 1000, di atas 35 kata minimal 2 per 1000, diukur pada badan
naskah tanpa rekomendasi. Cara memperbaiki: gabungkan kalimat yang berhubungan, jangan menambah
hiasan. Ditambahkan tiga tanda peringatan sebelum pengukuran, semuanya bentuk matriks yang berpindah
ke prosa.

### Hubungan kausal memperkuat pemisahan benang

Aturan sebelumnya menyebut rekomendasi sebagai penentu pemisahan. Ditambahkan: bila satu benang
menerangkan mengapa benang lain terjadi, keduanya dipertahankan terpisah, karena benang yang
menerangkan menajamkan diagnosis benang yang diterangkan.

### Bahan multitopik tidak ditulis di naskah

Sebelumnya naskah memuat paragraf penutup yang menyatakan bahwa suatu topik berada di luar lingkup.
Aturannya diubah: sampaikan kepada pengguna, jangan tulis di naskah. Pembaca tidak berkepentingan atas
isi bahan mentah, dan paragraf semacam itu memindahkan beban administratif kepadanya.

### Hasil uji

| Ukuran | Uji 1 | Uji 2 | Acuan |
||---|---|---|---|
| Rata-rata kata/kalimat | 20,3 | 20,5 | 17,4 dan 19,5 |
| >25 kata per 1000 | 13,0 | 11,5 | 11,1 dan 13,2 |
| >35 kata per 1000 | 2,9 | 3,2 | 3,1 dan 5,8 |
| Mubazir per 1000 | 3,7 | 2,5 | 8,5 dan 7,9 |

Pada uji 2, ambang kata mubazir dan ambang prosa terpotong keduanya melanggar pada penulisan pertama,
lalu lulus setelah satu lintasan perbaikan. Keduanya bekerja sebagai pemicu pemeriksaan, bukan target
gaya.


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
