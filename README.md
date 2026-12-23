# buat-shp

**Versi 1.9.1.** Riwayat perubahan dan hasil uji ada pada [CHANGELOG](CHANGELOG.md).

Skill untuk menyusun **Sintesa Hasil Pengawasan (SHP)** dari bahan pengawasan: LHP, matriks temuan,
laporan evaluasi, atau data pendukung lain.

Yang membedakannya dari template naskah: **struktur bab diturunkan dari bahan, bukan dari kerangka
baku.** Skill ini tidak menyediakan daftar bab yang harus diisi. Ia menginventaris satuan pernyataan
dari bahan, mengelompokkannya menjadi benang argumen, lalu menulis Ringkasan Eksekutif dan Rekomendasi
Strategis dari benang yang sudah terbentuk.

## Masalah yang dijawab

Naskah sintesa yang buruk hampir selalu gagal pada hal yang sama: ia menjadi ringkasan berbab dari
laporan sumber, bukan sintesa. Bab laporan disalin, setiap temuan dilaporkan, dan pembaca tetap tidak
tahu apa yang sebenarnya terjadi.

Skill ini memaksa tiga hal sebelum satu kalimat ditulis:

1. Bahan dipecah menjadi satuan yang dapat diuji, bukan diringkas.
2. Benang argumen dibentuk dari kondisi dan sebab, bukan dari susunan bab laporan.
3. Setiap benang memuat penalaran: mengapa bukti itu membuktikan klaim, bukan hanya angkanya.

## Bentuk keluaran

```
SINTESA HASIL PENGAWASAN (SHP)
[Judul]

Ringkasan Eksekutif

1. [Judul benang]
2. [Judul benang]
n. [Judul benang]

Rekomendasi Strategis
```

Empat unsur itu baku. Jumlah, judul, dan isi bagian bernomor diturunkan dari bahan. Bahan yang
mengangkat tata kelola menghasilkan benang tata kelola; bahan yang tidak menyinggungnya tidak akan
memilikinya.

Tidak menghasilkan blok tanda tangan, halaman nota dinas, atau blok metadata. Naskah berhenti pada
butir rekomendasi terakhir.

## Pasang

Skill berupa folder. Salin folder ini ke direktori skill yang dibaca perkakas Anda, atau letakkan di
mana pun lalu tunjuk foldernya saat meminta bantuan.

Tiga syarat yang menentukan pengenalan:

- nama folder `buat-shp` sama persis dengan nilai `name:` pada frontmatter `SKILL.md`;
- berkas `SKILL.md` berada di akar folder;
- tautan rujukan memakai jalur relatif terhadap folder itu.

Bila perkakas memindai folder skill saat mulai, mulai ulang aplikasi setelah menyalin. Skill juga dapat
dipakai tanpa perkakas sama sekali: buka `SKILL.md` dan ikuti isinya.

## Pakai

Sebutkan pekerjaannya, lampirkan bahannya.

```
Susun SHP dari laporan-laporan ini. Judulnya: Evaluasi Kesiapan Layanan Air Minum di
Kabupaten X Tahun 2025.
```

```
Buat sintesa hasil pengawasan dari matriks temuan yang saya lampirkan. Judulnya saya
serahkan pada usulan Anda.
```

Skill akan menanyakan tiga hal saja: judul, perlu referensi online atau tidak, dan aktor rekomendasi
bila bahan tidak menunjukkan siapa yang berwenang. Judul tidak pernah dikarang.

## Isi repo

```
SKILL.md                            instruksi utama untuk agen
PANDUAN.md                          panduan penggunaan untuk manusia
CHANGELOG.md                        riwayat versi, hasil uji, dan catatan cacat
references/
  prosa.md                          gerbang register, alur AREL, kalimat deduktif,
                                    bahasa efektif, transisi, penempatan
  verba.md                          prinsip verba: afiks, ketransitifan, kelaziman bentuk,
                                    keserasian makna verba dengan objek
  mesin-benang.md                   inventaris pointer, pembentukan benang, urutan, aturan tabel
  bukti-dan-keyakinan.md            tingkat keyakinan, konflik sumber, referensi online
  mutu-argumen.md                   tiga belas penyaring dan contoh kegagalan
  pola-bahasa.md                    pembersihan, pola tingkat bagian, pola rujukan dan arah, uji pembaca
  kedinasan.md                      lapis register kedinasan: dasar EYD V, pelonggaran K1–K10,
                                    formula posisi, leksikon resmi, penulisan permukaan
  humanizer-id/                     lapisan penyuntingan prosa bahasa Indonesia (humanizer-id 1.0.0)
    humanizer-id.md                 pola tulisan AI §1–§32, urutan prioritas
    pola-ai.md                      katalog P-01 sampai P-40
    kaidah-eyd.md                   EYD V dan KBBI
    kamus-frasa.md                  frasa klise dan penggantinya
examples/
  bahan-contoh.md                   masukan contoh (karangan)
  shp-contoh.md                     keluaran dari masukan itu
scripts/
  uji-pola.py                       pemeriksa mekanis pola 29 sampai 45, 51 sampai 54
```

## Prinsip yang ditanam

**Struktur turun dari bahan.** Tiga lapis: inventaris pointer, pembentukan benang, urutan sebab-akibat.
Penentu pemisahan benang adalah rekomendasi, bukan kemiripan sebab.

**Satu pertanyaan diagnostik.** SHP tidak meminta pembaca memilih di antara opsi. Yang dijawabnya: apa
yang sebenarnya terjadi, mengapa, dan seberapa kuat buktinya. Satu pertanyaan menyatukan seluruh bagian.

**AREL dengan reasoning wajib.** Assertion, Reasoning, Evidence, Link, ditambah pengecualian dan batas.
Reasoning menjawab mengapa bukti membuktikan klaim, berbeda dari mekanisme yang menjawab mengapa
keadaan itu terjadi. Ketika slot reasoning kosong, penulis mengisinya dengan pembanding "bukan X,
melainkan Y" karena kontras dapat diproduksi tanpa bukti.

**Delapan aturan isi yang tidak ditawar.** Antara lain: uji program terhadap tujuannya sendiri, laporkan
bukti yang membalik klaim, pisahkan kepatuhan penggunaan dari tercapainya manfaat, nyatakan batas
evaluasi secara terbuka, sebutkan penyebut, jangan mengarang, sebut nama pihak, dan jangan menyebut
dokumen bahan.

**Bahasa analitis formal, bukan bahasa pendek.** Kepadatan dan kalimat beranak kalimat dipertahankan.
Daftar periksa dipakai untuk membuang kalimat yang tidak menambah fakta, bukan untuk memendekkan naskah,
dan tidak menjatuhkan kalimat yang menyebut ulang objek atau argumen.

**Rujukan mendahului keringkasan.** Pembaca manusia tidak menyimpan kalimat sebelumnya seperti mesin.
Penunjuk "itu", "hal itu", "keduanya", atau "selisihnya" tidak dipakai untuk menggantikan argumen;
objek atau inti argumennya disebut ulang. Pengulangan yang memulihkan konteks bukan kemubaziran
(pola 37).

**Register kedinasan, bukan esai.** Naskah dibaca sebagai naskah dinas lembaga: kalimat lengkap tanpa
fragmen, pembuka formula ("Hasil pengawasan menunjukkan bahwa ...") satu per benang, "bahwa" paling
banyak dua per kalimat, "tersebut" boleh di dalam kalimat dengan rujukan tunggal, pasif resmi boleh
pada kalimat lingkup, penilaian umum, batas, dan rekomendasi, dan penulisan jabatan, instansi,
peraturan, tanggal, angka, serta satuan mengikuti EYD V. Sepuluh butir yang dilonggarkan dan batasnya
ada pada `references/kedinasan.md`; basa-basi kedinasan tanpa isi tetap dilarang dan dihitung pola 36.

**Titik dua dan titik koma bukan perekat argumen.** Di badan argumen titik koma nol. Titik dua hanya
untuk pemerincian daftar, label, atau kutipan. Hubungan klaim, bukti, dan akibat dinyatakan dengan
kata penghubung atau anak kalimat, atau dipecah menjadi kalimat utuh.

**Lapisan humanizer-id.** Pola tulisan AI berbahasa Indonesia (`humanizer-id`) dipakai pada lintasan
kedua, sesudah pola bahasa 1–54. Urutan prioritasnya: aturan isi dan bentuk baku SHP lebih dahulu,
lalu sampel penulis atau gaya selingkung instansi, lalu kaidah EYD V dan KBBI, lalu lapis register
kedinasan, lalu gerbang register formal analitis, baru pola humanizer-id. Titik pertentangan
diselesaikan pada tabel di `references/pola-bahasa.md`.

## Hasil uji

Diuji pada bahan karangan: pengelolaan sarana air minum perdesaan, 14 temuan, 3 kasus pembalik, 5
pernyataan batas. Bahan dipilih karena berbeda dari SHP acuan, untuk menguji apakah struktur benar-benar
turun dari bahan.

Hasil: enam benang, tidak satu pun menyalin kerangka SHP acuan. Dua bab pada SHP acuan hilang sebagai
bab, dan isinya masuk sebagai mekanisme di dalam benang.

Irama kalimat dibandingkan dua SHP acuan:

| Berkas | Rata-rata kata/kalimat | >25 kata per 1000 | Mubazir per 1000 |
|---|---|---|---|
| SHP acuan 1 | 17,4 | 11,1 | 8,5 |
| SHP acuan 2 | 19,5 | 13,2 | 7,9 |
| Hasil skill | 20,3 | 13,0 | 3,7 |

Yang belum diuji: topik di luar sarana publik dan BUMN seperti pengadaan barang/jasa, dana desa,
atau keuangan daerah. Uji pada bahan nyata telah dilakukan pada tiga laporan penilaian maturitas
manajemen risiko BUMN (2025) dengan versi 1.9.0; hasilnya melahirkan pola 51 sampai 54 pada versi
1.9.1.

## Rujukan kaidah bahasa

- Badan Pengembangan dan Pembinaan Bahasa, *Seri Penyuluhan Bahasa Indonesia: Bentuk dan Pilihan Kata*,
  Mustakim dkk., 2025, ISBN 978-634-00-2064-9.
- Badan Bahasa, *Seri Penyuluhan Bahasa Indonesia: Kalimat*.
- I D. K. T. A. Laksanti, "Verba Berafiks Me(N)- dan Ber- dalam Bahasa Indonesia", *Deskripsi Bahasa*,
  Universitas Gadjah Mada, 2023.
- "Verba Berpreposisi dalam Bahasa Indonesia", *Diksi*, Universitas Negeri Yogyakarta.
- KBBI sebagai acuan kelaziman dan contoh pemakaian.

## Lisensi

MIT. Lihat [LICENSE](LICENSE).
