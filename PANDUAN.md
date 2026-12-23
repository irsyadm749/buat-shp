# Panduan Penggunaan

Panduan ini untuk manusia. Agen membaca `SKILL.md`; berkas ini menjelaskan cara memakainya.

## Untuk apa

Menyusun **Sintesa Hasil Pengawasan (SHP)** dari bahan pengawasan: LHP, matriks temuan,
laporan evaluasi, data statistik, atau gabungan semuanya.

Berbeda dari `buat-policy-brief`. Policy brief mengatur bentuk naskah untuk pengambil keputusan.
Skill ini mengatur cara menyatukan banyak temuan menjadi satu argumen. Keduanya berdiri sendiri
dan tidak saling memanggil.

## Bentuk yang dihasilkan

```
SINTESA HASIL PENGAWASAN (SHP)
[Judul]

Ringkasan Eksekutif

1. [Judul benang]
2. [Judul benang]
n. [Judul benang]

Rekomendasi Strategis
```

Bagian bernomor tidak baku. Jumlah dan judulnya diturunkan dari bahan. Bahan yang mengangkat
tata kelola menghasilkan benang tata kelola; bahan yang tidak menyinggungnya tidak akan
memilikinya.

## Cara memakai

Sebutkan pekerjaannya, lampirkan bahannya.

> Susun SHP dari laporan-laporan ini. Judulnya: Evaluasi Kesiapan Layanan Air Minum di
> Kabupaten X Tahun 2025.

> Buat sintesa hasil pengawasan dari matriks temuan yang saya lampirkan. Judulnya saya serahkan
> pada usulan Anda.

> Susun SHP dari bahan ini. Silakan cari referensi online untuk data pembanding harga air
> regional.

## Yang ditanyakan agen

Tiga hal, dan tidak lebih kecuali bahan tidak menjawabnya:

1. **Judul.** Selalu ditanya. Agen tidak mengarang judul tanpa persetujuan.
2. **Perlukah referensi online.** Ditawarkan sekali. Pencarian hanya berjalan bila Anda minta.
3. **Aktor rekomendasi.** Bila bahan tidak menunjukkan siapa yang berwenang.

## Yang membuat hasil lebih baik

- **Bahan mentah, bukan ringkasan.** LHP dan matriks temuan menghasilkan sintesa yang jauh lebih
  baik daripada ringkasan yang sudah dipadatkan, karena angka dan penyebutnya masih utuh.
- **Sebutkan cakupan.** Periode, jumlah sampel, dan wilayah yang diperiksa. Tanpa itu agen akan
  menebak atau bertanya.
- **Sebutkan batas yang Anda ketahui.** Aspek yang sengaja tidak diperiksa, data yang belum
  tersedia. Batas yang dinyatakan sejak awal lebih baik daripada ditemukan di tengah.
- **Sebutkan aktor yang berwenang** bila bahan tidak jelas.

## Yang perlu diperiksa manusia sebelum menyerahkan

1. **Status peraturan.** Nomor dan keberlakuannya berubah. Periksa yang dirujuk sebagai dasar
   kewenangan.
2. **Rekonsiliasi angka.** Angka yang muncul di dua tempat harus sama, atau selisihnya
   dijelaskan.
3. **Penyebut.** Setiap angka harus punya periode, cakupan, dan penyebut.
4. **Kewenangan aktor rekomendasi.** Rekomendasi harus dapat dijalankan penerimanya.
5. **Klaim tentang pihak lain.** Bila naskah menyatakan suatu instansi belum melakukan sesuatu,
   pastikan sumbernya ada dan statusnya masih berlaku.
6. **Rujukan dokumen bahan.** Naskah tidak boleh menyebut nama, nomor, judul, atau nama berkas
   LHP, notisi, kertas kerja, atau matriks temuan yang menjadi bahan. Yang boleh disebut hanya
   dokumen rujukan kriteria atau argumen dan dokumen objek.
7. **Tanda baca perekat.** Titik koma di badan argumen harus nol. Titik dua hanya untuk pemerincian
   daftar, label, atau kutipan, bukan untuk menyambung klaim dengan bukti.
8. **Bunyi kedinasan.** Tiap kalimat lengkap dengan subjek dan predikat. Pembuka formula ("Hasil
   pengawasan menunjukkan bahwa ...") paling banyak satu per benang, "bahwa" paling banyak dua per
   kalimat, dan tidak ada basa-basi dari daftar hitam seperti "adapun" atau "pada saat ini".
9. **Penulisan permukaan.** Jabatan, instansi, nama peraturan, tanggal, angka, dan satuan mengikuti
   tabel EYD V pada `references/kedinasan.md` §6.
10. **Rujukan pendek.** Tiap kalimat dapat dibaca sendiri. "Itu", "hal itu", "keduanya", atau
   "penyebabnya" tidak dipakai untuk menggantikan argumen yang disebut kalimat sebelumnya; naskah
   sudah menyebut ulang objek atau inti argumennya.

## Berkas

```
SKILL.md                          instruksi utama untuk agen
PANDUAN.md                        berkas ini
CHANGELOG.md                      riwayat versi
references/
  prosa.md                        gerbang register, alur AREL, kalimat deduktif, bahasa efektif,
                                  transisi, penempatan, menunjukkan bukan menyangkal
  kedinasan.md                    register kedinasan: dasar EYD V, pelonggaran K1–K10, formula posisi,
                                  leksikon resmi, penulisan permukaan
  verba.md                        prinsip verba, afiks, ketransitifan, kelaziman bentuk,
                                  keserasian makna verba dengan objek
  mesin-benang.md                 inventaris pointer, pembentukan benang, urutan, aturan tabel
  bukti-dan-keyakinan.md          tingkat keyakinan, konflik sumber, referensi online
  mutu-argumen.md                 tiga belas penyaring dan contoh kegagalan
  pola-bahasa.md                  pembersihan, pola tingkat bagian, pola rujukan dan arah, lapisan
                                  humanizer-id, uji pembaca
  humanizer-id/                   lapisan penyuntingan prosa bahasa Indonesia (humanizer-id 1.0.0):
                                  humanizer-id.md, pola-ai.md, kaidah-eyd.md, kamus-frasa.md
scripts/
  uji-pola.py                     pemeriksa mekanis pola 29 sampai 45, 51 sampai 54
```

## Yang tidak dihasilkan

- **Blok tanda tangan.** Naskah berhenti pada butir rekomendasi terakhir. Nama pejabat, tanggal, dan
  keterangan tanda tangan elektronik ditambahkan sendiri oleh pengguna saat finalisasi.
- **Halaman nota dinas dan blok metadata.** Tidak ada nomor nota dinas, tembusan, atau tabel
  sektor/tema/topik/klaster di awal naskah.
- **Berkas .docx.** Keluaran berupa teks Markdown.
- **Rujukan ke dokumen bahan.** Naskah tidak menyebut LHP, notisi, kertas kerja, atau matriks temuan
  yang menjadi bahan; rujukan hanya untuk dokumen kriteria atau argumen dan dokumen objek.

## Berkas pendukung tidak disertakan

Skill ini menghasilkan teks. Konversi ke .docx dapat dilakukan dengan membuka Markdown di Word
atau LibreOffice, atau dengan skrip pada skill `buat-policy-brief` bila lingkungan menyediakan
`uv`.
