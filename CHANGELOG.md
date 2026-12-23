# Riwayat Versi

## 1.9.1

Pola 51 sampai 54 dan tiga penajaman dari penyuntingan pengguna atas naskah SHP lintas BUMN:
kalimat topik Ringkasan Eksekutif tanpa aktor, uraian kewenangan pada pengantar rekomendasi, deiksis
"seperti ini", dan istilah "ambang batas" yang dipendekkan.

### Temuan dari penyuntingan pengguna

Pengguna menyesuaikan naskah SHP yang ditulis dengan versi 1.9.0 (SHP maturitas manajemen risiko
tiga BUMN). Dari sekitar 30 titik perubahan, kebiasaan penulis yang belum tertangkap skill:
(1) paragraf Ringkasan Eksekutif dibuka kalimat topik pendek tanpa aktor dan tanpa angka
("Kerangka risiko belum operasional."); (2) pengantar rekomendasi memuat uraian kewenangan aktor yang
panjang; (3) "seperti ini" dipakai menggantikan objek bernama; (4) "ambang pemicu" dipakai
bergantian dengan "ambang batas"; (5) klausa "ketika ..." dipakai untuk menyatakan sebab-akibat
tanpa arah; (6) istilah bahan "ditindaklanjuti" diganti "dijalankan", sehingga satu hal punya dua
nama. Penulis juga menambahkan "yang dilakukan penilaian" pada "lintas BUMN" sebagai pilihan diksi,
dan mengganti "memperkuat" menjadi "memperburuk" untuk keadaan yang memburuk; penggantian verba
terakhir itu dijadikan aturan keserasian makna verba (bagian 11 `verba.md`).

### Aturan baru

**51. Kalimat topik tanpa aktor dan tanpa bukti di Ringkasan Eksekutif.** Paragraf Ringkasan dibuka
kalimat pendek yang hanya menamai aspek, lalu buktinya menyusul. Hapus kalimat itu, mulai langsung
dari keadaan yang menyebut aktor, angka, atau nama objek. Kalimat topik yang memuat klaim sekaligus
aktor atau angka tetap dipakai.

**52. Uraian kewenangan pada pengantar rekomendasi.** Pengantar rekomendasi cukup menyebut aktor
penerima beserta singkatannya, lalu "agar:". Uraian kewenangan yang panjang dipindahkan ke butir yang
memerlukannya, atau dihapus karena sudah terbaca dari nama jabatan dan bunyi butir.

**53. Deiksis "seperti ini" yang menggantikan objek bernama.** "Seperti ini" diganti nama objeknya
atau "objek tersebut"; sejalan dengan pola 37.

**54. Istilah "ambang batas" dipendekkan menjadi "ambang pemicu".** Pakai "ambang batas" utuh, dan
"ambang batas pemicu" bila yang dimaksud nilai pemicu.

### Perubahan pada berkas

- `SKILL.md`: versi 1.9.1, rujukan pola menjadi 1 sampai 54, Langkah 6 menambah aturan pengantar
  rekomendasi tanpa uraian kewenangan.
- `references/pola-bahasa.md`: pola 51 sampai 54, klausa "ketika" dan istilah "ditindaklanjuti" pada
  bagian pola 31, daftar periksa 49 sampai 52, rentang pola diperbarui.
- `references/kedinasan.md`: tabel formula pengantar rekomendasi menambah bentuk "... kepada [aktor],
  agar:" dan larangan uraian kewenangan panjang.
- `references/verba.md`: bagian 11 keserasian makna verba dengan objek dan arah keadaan (memperkuat,
  memperburuk, meningkatkan, menurunkan); "Yang tidak boleh diubah" menjadi bagian 12.
- `scripts/uji-pola.py`: pola 53 dan 54 ditambahkan; pengecualian "Hal ini ditunjukkan oleh ..."
  pada pola 37 agar tidak tertangkap sebagai rujukan pendek (pola 46).

## 1.9.0

Pola 46 sampai 50: bukti disajikan sebagai sebab, akibat belum diuji ditulis sebagai fakta, personifikasi
subjek abstrak, istilah baku dipendekkan, dan tahun konkret pada penyebutan pertama.

### Temuan dari penyuntingan pengguna

Pengguna menyesuaikan naskah SHP yang ditulis dengan versi 1.8.0. Dari sekitar 25 titik perubahan,
lima kebiasaan penulis belum tertangkap skill: (1) "karena" dipakai untuk menyambung bukti, bukan
sebab; (2) akibat yang belum diuji ditulis sebagai fakta ("keyakinan belum diberikan");
(3) subjek abstrak dipersonifikasi ("tindak lanjut rekomendasi tidak memiliki pihak yang memantau");
(4) istilah baku dipendekkan di sebagian kalimat ("dasar keputusan" di samping "pengambilan keputusan",
"kejadian" di samping "kejadian risiko"); (5) "tahun penilaian" dipakai tanpa tahun konkret.
Kiasan "berhenti pada" juga ditambahkan ke pola 38.

### Aturan baru

**46. Bukti disajikan sebagai sebab.** "Karena" tidak dipakai untuk menyambung klausa yang berisi
bukti atau tempat keadaan terlihat. Pakai "tampak pada", "tercermin pada", "terlihat pada", atau
"ditunjukkan oleh". Uji: bila klausa sesudahnya dihapus, apakah keadaan sebelumnya tetap terjadi?
Bila ya, itu bukti, bukan sebab.

**47. Akibat yang belum diuji ditulis sebagai fakta.** Untuk penilaian yang belum dilakukan, tulis
"belum dapat dipastikan", "belum dapat dinilai", atau "belum dapat disimpulkan", bukan "belum
diberikan".

**48. Personifikasi subjek abstrak.** "Tindak lanjut rekomendasi tidak memiliki pihak yang memantau"
diganti "tidak ada pemantauan atas tindak lanjut rekomendasi".

**49. Istilah baku yang dipendekkan.** Pakai istilah utuh pada setiap kemunculan: "pengambilan
keputusan", "kejadian risiko", "skor maturitas risiko", "peran lini pertama".

**50. Tahun atau nomor konkret pada penyebutan pertama.** "Tahun penilaian" ditulis "tahun
penilaian yaitu tahun 2025" pada penyebutan pertama, lalu boleh singkat sesudahnya.

### Perubahan pada berkas

- `SKILL.md`: versi 1.9.0, rujukan pola menjadi 1 sampai 50.
- `references/pola-bahasa.md`: pola 46 sampai 50, kiasan "berhenti pada" pada pola 38, daftar periksa
  44 sampai 48, rujukan rentang pola diperbarui.
- `scripts/uji-pola.py`: belum ditambah pemeriksaan baru untuk pola 46 sampai 50.

## 1.8.0

Pola 38 sampai 45: diksi kiasan, kata tunjuk "itu", kata tugas terpangkas, pelaku pasif di belakang,
deret tanpa penyambung, penanda contoh, "di" untuk pihak, dan pimiringan istilah asing. Batas dan
simpulan benang tidak lagi wajib di setiap akhir benang.

### Temuan dari penggunaan nyata

Naskah SHP yang disusun dengan versi 1.7.0 memperlihatkan delapan kebiasaan yang belum tertangkap
skill: diksi kiasan ("berpijak", "diserap", "menjangkau", "bertumpu") menggantikan hubungan lugas;
"itu" dipakai lebih sering daripada "tersebut"; kata tugas dipangkas sehingga frasa bertumpuk tanpa
hubungan; nama pihak diletakkan di ujung kalimat pasif sebagai keterangan tempat; deret kasus tanpa
penyambung pembanding; contoh tanpa penanda; "di" untuk pihak; dan istilah asing tanpa pemiringan.
Selain itu batas dan simpulan ditulis seragam di setiap akhir benang sebagai formula.

### Aturan baru

**38.** Diksi kiasan yang menggantikan hubungan formal: "berpijak", "berpijakan", "bertumpu",
"melekat", "menjangkau", "diserap", "bergerak", "melahirkan", "menelan", "mengakar", "membumi",
"mencerminkan", "pilar", dan "tonggak" diganti hubungan lugas: berdasarkan, didasarkan pada,
mencakup, dikaitkan dengan, menjadi bagian dari.

**39.** "Itu" sebagai kata tunjuk pengganti "tersebut". Kata tunjuk yang mengikat ke objek yang
sudah disebut memakai "tersebut", bukan "itu". Bila rujukannya lebih dari satu kalimat sebelumnya atau
berupa argumen, sebut ulang nama objeknya (pola 37). Jangan menukar semua "itu" secara mekanis.

**40.** Pemadatan dengan menghilangkan kata tugas. Kata tugas seperti "dengan", "oleh", "pada",
"kepada", "bagi", "dalam", "terhadap", "untuk", dan "serta" dipasangkan kembali bila kalimat
menuntutnya: "didukung oleh", "disampaikan kepada", "terdiri atas", "mengacu pada".

**41.** Pelaku pasif di belakang kalimat sebagai keterangan tempat. "Batas kuantitatif selera risiko
belum disajikan terpisah di JIEP" diganti "JIEP belum menyajikan batas kuantitatif selera risiko
secara terpisah". Nama pihak menjadi subjek kalimat aktif; "di [nama pihak]" tidak dipakai untuk
menyebut pelaku.

**42.** Deret kasus tanpa penyambung pembanding. "Pada X, ... Pada Y, ..." dibuka dengan penyambung
pembanding: "sedangkan", "sementara itu", "berbeda dengan", "sebaliknya", "di sisi lain".

**43.** Penanda contoh yang dihilangkan. Biasakan memakai "misalnya", "contohnya", "antara lain",
atau "seperti" sebelum contoh, paling banyak satu penanda per benang, dan tidak pada daftar yang
memang lengkap.

**44.** "Di" untuk pihak atau objek. Pakai "pada" untuk pihak, objek, dokumen, waktu, bagian,
parameter, dan instrumen; "di" tetap untuk tempat fisik dan wilayah.

**45.** Istilah asing tanpa pemiringan. Kata atau frasa asing yang dipakai eksplisit ditulis miring
pada setiap kemunculan; nama lembaga, nama dokumen resmi, dan singkatan resmi tidak dimiringkan.

### Perubahan pada berkas

- `SKILL.md`: versi 1.8.0, batas dan simpulan benang tidak lagi wajib di setiap akhir benang, rujukan
  pola menjadi 1 sampai 45.
- `references/prosa.md`: batas simpulan menjadi opsional dan diletakkan sebagai anak kalimat.
- `references/mesin-benang.md`: pengecualian dan batas menjadi "bila ada" dan "bila perlu"; peringatan
  baru tentang batas mekanis di akhir setiap benang.
- `references/pola-bahasa.md`: pola 38 sampai 45, daftar periksa 36 sampai 43, dan rujukan rentang
  pola diperbarui.
- `scripts/uji-pola.py`: pemeriksaan mekanis pola 38, 39, 41, dan 44; keluaran menjadi empat belas
  angka.

## 1.7.0

Pola 37: rujukan pendek ke argumen; pengulangan yang memulihkan konteks bukan kemubaziran.

### Temuan: pembaca dianggap menyimpan kalimat sebelumnya seperti mesin

Aturan rujukan yang ada hanya menguji pembukaan paragraf (pola 29) dan penyebutan pihak (pola 30).
Di dalam paragraf, kalimat masih boleh merujuk argumen, rangkaian sebab-akibat, atau hasil perbandingan
hanya dengan "itu", "hal itu", "keduanya", atau "penyebabnya" meskipun antesedennya berada pada kalimat
sebelumnya. Contoh SHP di skill sendiri memuat tiga bentuk ini:

> Kedua ukuran bergerak berlawanan, dan itu tidak mungkin terjadi bila keduanya mengukur hal yang sama.
>
> Penyebabnya dapat dipisahkan dari pagu, karena ...
>
> Keduanya keadaan yang berlaku umum dan muncul setelah konstruksi.

Aturan "bahasa efektif" pada `prosa.md` memperkuat kebiasaan itu dari arah lain. Daftar periksa
menanyakan "apakah kalimat ini dapat dihapus tanpa kehilangan fakta", dan uji yang sama dipakai pada
audit contoh. Kalimat yang hanya menyebut ulang objek atau inti argumen dianggap calon hapus karena
tidak membawa fakta baru, padahal yang dibawanya konteks. Akibatnya naskah ditulis seolah-olah
pembaca selalu membaca berurutan dan mengingat kalimat sebelumnya. Pembaca manusia tidak bekerja
begitu: ia membaca berpindah bagian, melewati tabel, membuka naskah di tengah, berhenti lalu kembali.
Perbedaan ini bukan soal kemubaziran, melainkan perbedaan ingatan manusia dan mesin atas konteks.

### Aturan baru

**37. Rujukan pendek ke argumen yang menuntut pembaca mengingat konteks.** "Itu", "hal ini", "hal itu",
"hal tersebut", "keadaan itu", "keduanya", "ketiganya", "penyebabnya", "akibatnya", dan "selisihnya"
tidak dipakai untuk menggantikan argumen, rangkaian sebab-akibat, atau hasil perbandingan, meskipun
antesedennya berada pada kalimat yang baru saja dibaca. Ganti dengan frasa yang menyebut isinya, atau
ulangi objek dan angkanya. "X itu" dan "X tersebut" tetap sah bila X nama objek yang spesifik dan
disebut pada kalimat yang sama; bila objeknya lebih dari satu kalimat sebelumnya atau ada kandidat
lain di antaranya, sebut ulang namanya. Ujinya: tutup semua kalimat sebelumnya, lalu baca kalimat itu
sendiri.

**Pengulangan yang memulihkan konteks bukan kemubaziran.** Definisi "efektif" ditambah syarat: tidak
ada kata yang dapat dihapus tanpa mengubah makna atau tanpa memindahkan satu langkah penafsiran kepada
pembaca. Daftar tertutup kata mubazir tetap tertutup dan tidak memuat pengulangan objek, angka, atau
inti argumen. Uji hapus pada daftar periksa dan audit contoh tidak menjatuhkan kalimat yang menyebut
ulang objek atau argumen untuk memulihkan konteks.

### Perubahan pada berkas

- `SKILL.md`: versi 1.7.0, butir rujukan diperluas menjadi antarparagraf dan antarkalimat dengan
  prinsip ingatan manusia dan mesin, rujukan pola 37, skrip menjadi sepuluh angka.
- `references/pola-bahasa.md`: pola 37 ditambahkan; pembuka bagian rujukan menyebut pola 37; pola 29
  dan 31 diberi batas ke pola 37; "Yang tidak boleh disentuh" memuat pengulangan yang memulihkan
  konteks; tabel pertentangan memuat baris "itu/hal itu/keduanya"; pemeriksaan mekanis menjadi lima
  belas butir dengan butir 7 baru; daftar periksa menjadi 35 butir; prosedur audit contoh ditambah
  uji kata tunjuk; "Sepuluh butir di atas" diperbaiki menjadi "Butir-butir di atas".
- `references/prosa.md`: definisi bahasa efektif, bagian "Kejelasan rujukan mendahului keringkasan"
  diperluas ke argumen dan ingatan pembaca, contoh kedua, dan pengecualian daftar tertutup.
- `references/kedinasan.md`: K3 dibatasi ke objek, bukan argumen; daftar yang tetap berlaku memuat
  pola 37.
- `examples/shp-contoh.md`: tiga rujukan pendek diganti dengan penyebutan ulang objek atau argumen
  ("Penyebabnya" menjadi "Penyebab penumpukan alokasi", "Keduanya keadaan" menjadi "Ketidakaktifan
  kelompok pengelola dan belum tercatatnya sarana sebagai aset desa", ", dan itu tidak mungkin
  terjadi" menjadi "padahal dua ukuran yang mengukur hal yang sama bergerak searah").
- `scripts/uji-pola.py`: menambah `pola37` (kalimat di dalam paragraf yang dibuka kata tunjuk dan
  "itu" lepas sebagai pengganti klausa sebelumnya). Keluaran menjadi sepuluh angka.
- `README.md`, `PANDUAN.md`, `CONTRIBUTING.md`: versi, prinsip rujukan, butir pemeriksaan manusia,
  jumlah angka.

### Pengujian

- `uji-pola.py` pada `examples/shp-contoh.md` sebelum perubahan: `pola37=3`; sesudah perubahan:
  `pola29=0 pola37=0 pola30=0 karena_itu=0 disebabkan_karena=0 pola32=0 pola33=0 pola34=0 pola35=0
  pola36=0`, kode keluar 0.
- `pola37` diuji pada kalimat buatan: "Penyebabnya dapat dipisahkan dari pagu." (1), "Keduanya
  bergerak berlawanan." (1), dan ", dan itu tidak mungkin terjadi" (1) menghasilkan `pola37=3`;
  "Kedua ukuran bergerak berlawanan" dan "Karena itu rasionya membaik" tidak dihitung pola37.
- Contoh SHP diukur dengan pengukur yang sama sebelum dan sesudah perubahan: rata-rata 20,2 menjadi
  20,3 kata per kalimat, kalimat di atas 25 kata 11,4 menjadi 11,3 per 1000, di atas 35 kata tetap
  2,0 per 1000. Daftar tertutup kata mubazir tidak bertambah karena pengulangan yang ditambahkan bukan
  anggota daftar.

## 1.6.0

Lapis register kedinasan: kalimat resmi lembaga yang tetap baku dan tetap bernalar.

### Temuan: naskah terdengar seperti esai, bukan naskah dinas

Sampai 1.5.0 skill ini hanya punya dua lapis bahasa: gerbang register analitis pada `prosa.md` dan
daftar larangan pada `pola-bahasa.md` beserta humanizer-id. Keduanya secara sadar menghapus bentuk
resmi yang lazim pada naskah dinas: pembuka formula ("Hasil pengawasan menunjukkan bahwa ..."), pasif
impersonal ("pengujian dilakukan terhadap ..."), kata tunjuk "tersebut", "bahwa" berlapis, dan
penghubung resmi. Akibatnya naskah yang lolos semua aturan tetap terbaca sebagai karangan analitis:

> Sarana itu sebagian besar berdiri. Yang tidak tercapai adalah layanan.

Kalimat fragmen dan pembalikan cleft adalah bentuk kolom opini. Tidak ada satu pun aturan di skill yang
mengatur register kedinasan, dan tidak ada rujukan resmi yang dipakai untuk itu.

Telaah regulasi menunjukkan yang dibakukan negara hanya ejaan dan istilah (EYD Edisi V, KBBI, PUPI)
serta bentuk naskah dinas (Permen PANRB 80/2012 dicabut Permen PANRB 15/2017; kini Permendagri 1/2023
untuk pemda dan Permen PANRB 21/2021 untuk internal PANRB). Tidak ada peraturan yang membakukan gaya
bahasa kedinasan, dan SHP bukan salah satu jenis naskah dinas. Karena itu lapis ini ditulis sebagai
lapis gaya dengan batas, dan gaya selingkung instansi ditempatkan lebih tinggi.

### Aturan baru

- **`references/kedinasan.md`** memuat dasar yang mengikat, enam ciri kalimat kedinasan, tabel
  pelonggaran K1 sampai K10, formula yang sah menurut posisi, leksikon resmi (daftar putih dan daftar
  hitam), tabel penulisan permukaan menurut EYD V, contoh sebelum-sesudah, dan hal yang tidak
  dilonggarkan.
- **Pelonggaran K1-K10.** Pembuka formula satu per benang yang membawa klaim; dua "bahwa" per kalimat;
  "tersebut" dan "dimaksud" di dalam kalimat dengan rujukan tunggal; pasif impersonal pada kalimat
  lingkup, penilaian umum, batas, dan rekomendasi; nominalisasi sebagai subjek atau objek; penghubung
  resmi satu per benang; "Berdasarkan uraian tersebut, dapat disimpulkan bahwa ..." sekali dalam
  naskah; "dalam rangka" + nomina, "sehubungan dengan" + hal konkret, "dalam hal" + klausa syarat;
  "kami" pada pengantar rekomendasi.
- **Kalimat lengkap.** Fragmen, kalimat tanya, dan seruan tidak dipakai. Ini menutup celah yang
  membuat contoh bernada esai.
- **Daftar hitam kedinasan.** "Adapun", "perlu kami sampaikan", "sehubungan dengan hal tersebut",
  "dalam hal ini", "pada saat ini", "adalah merupakan", "dalam rangka untuk", "agar supaya", "seperti
  misalnya", "demikian disampaikan", dan "atas perhatiannya" tetap dilarang (pola 36).
- **Pola 35 dan 36.** Kalimat dengan tiga "bahwa" atau lebih, dan basa-basi kedinasan dari daftar
  hitam.
- **Urutan prioritas diperbarui.** Aturan isi SHP, lalu sampel penulis atau gaya selingkung instansi,
  lalu EYD V dan KBBI, lalu lapis kedinasan, lalu gerbang register analitis, lalu humanizer-id.

### Perubahan pada berkas

- `SKILL.md`: versi 1.6.0, rujukan register kedinasan pada langkah 8, butir "Periksa register
  kedinasan", berkas rujukan baru, skrip menjadi sembilan angka dan pola 29 sampai 36.
- `references/kedinasan.md`: berkas baru.
- `references/pola-bahasa.md`: judul dan pembuka menjadi "analitis dalam register kedinasan", bagian
  baru "Lapis register kedinasan", enam baris baru pada tabel penyelesaian pertentangan, empat butir
  baru pada periksa sebelum menyerahkan, pemeriksaan mekanis menjadi empat belas butir.
- `references/prosa.md`: gerbang register menyebut register kedinasan, empat entri daftar mubazir
  diberi catatan pelonggaran.
- `references/verba.md`: catatan K4 pada §4.
- `references/humanizer-id/humanizer-id.md`: urutan prioritas menyebut lapis kedinasan.
- `examples/shp-contoh.md`: ditulis ulang ke register kedinasan. Angka, penyebut, dan argumen tetap.
  Fragmen dan pembalikan cleft dihapus, pembuka formula dipakai pada dua benang, kesalahan tulis
  "saranganya" dan istilah "existing" diperbaiki, "antar perangkat" menjadi "antarperangkat".
- `scripts/uji-pola.py`: menambah `pola35` (kalimat dengan tiga "bahwa" atau lebih) dan `pola36`
  (basa-basi kedinasan). Keluaran menjadi sembilan angka.
- `README.md`, `PANDUAN.md`, `CONTRIBUTING.md`: versi, daftar berkas, prinsip, butir pemeriksaan.

### Pengujian

- `uji-pola.py` pada `examples/shp-contoh.md`: `pola29=0 pola30=0 karena_itu=0 disebabkan_karena=0
  pola32=0 pola33=0 pola34=0 pola35=0 pola36=0`, kode keluar 0.
- Contoh baru diukur: rata-rata 20,8 kata per kalimat, kalimat di atas 25 kata 12,0 per 1000, di atas
  35 kata 2,4 per 1000. Contoh lama 19,4; 11,9; 1,5 dengan pengukur yang sama.
- Nisbah angka contoh lama dan baru dibandingkan: tidak ada angka yang hilang; tiga kemunculan
  tambahan (penyebut 1.284 pada 877 sarana, tahun 2025 pada akhir periode, dan 32,1% aset desa pada
  Ringkasan Eksekutif) semuanya sudah ada di badan contoh.
- `pola35` dan `pola36` diuji pada kalimat buatan: satu kalimat dengan tiga "bahwa" menghasilkan
  `pola35=1`, empat frasa daftar hitam menghasilkan `pola36=4`.


## 1.5.0

Pola 34: titik dua dan titik koma bukan perekat argumen; titik koma nol di badan argumen.

### Temuan: argumen dirakit dengan titik dua dan titik koma

Naskah SHP lima BUMD memakai 48 titik koma atau 11,0 per 1.000 kata dan 15 titik dua. Sebanyak 40
dari 72 blok prosa memakai salah satunya. Contoh SHP di skill sendiri hanya memakai 3,3 titik koma
per 1.000 kata, sehingga gejala ini bukan bawaan contoh melainkan akibat cara skill mengajarkan
perakitan kalimat.

Bentuk yang muncul seperti ini:

> Kapasitas risiko belum ditetapkan pada kelima BUMD: parameter kapasitas risiko berada pada Fase 1
> di tiga BUMD dan Fase 2 di dua BUMD.

> Tidak satu pun dari kelima BUMD menetapkan kriteria dan ambang batas eskalasi risiko dari Direksi
> kepada Dewan Komisaris atau Dewan Pengawas; parameter eskalasi permasalahan kepada Dewan
> Komisaris/Dewan Pengawas berada pada Fase 1 di dua BUMD dan Fase 2 di tiga BUMD.

Titik dua dan titik koma sah menurut kaidah, tetapi di badan argumen keduanya merapatkan klaim,
bukti, dan akibat menjadi satu kalimat. Register naskah kedinasan menuntut hubungan antarklausa
dinyatakan dengan kata penghubung atau anak kalimat. Penyebab langsungnya ada di `references/prosa.md`:
"titik dua untuk membuka rincian" tercantum sebagai salah satu dari tiga cara menyambung klaim dan
bukti, dan tidak ada aturan yang membatasi fungsi tanda baca.

### Aturan baru

**34. Titik dua dan titik koma sebagai perekat argumen.** Di badan argumen, hubungan klaim, bukti,
sebab, dan akibat dinyatakan dengan kata penghubung atau anak kalimat, atau dipecah menjadi dua
kalimat. Titik koma di badan argumen harus nol. Titik dua hanya untuk mengantar pemerincian yang
benar-benar berupa daftar, menutup label atau kolom, atau mengantar kutipan langsung. Titik koma
hanya untuk daftar bertingkat yang butirnya sudah memuat koma. Aturan ini berlaku juga pada
Ringkasan Eksekutif.

### Perubahan pada berkas

- `SKILL.md`: versi 1.5.0, butir "Periksa tanda baca perekat" pada lintasan kedua, rujukan pola 34.
- `references/prosa.md`: "titik dua untuk membuka rincian" dicabut dari cara menyambung klaim dan
  bukti. Bagian baru "Tanda baca bukan perekat argumen" memuat aturan dan contoh sebelum-sesudah.
  Dua contoh prosa yang memakai titik dua atau titik koma sebagai perekat ikut diperbaiki.
- `references/pola-bahasa.md`: pola 34 ditambahkan, daftar periksa dan pemeriksaan mekanis
  disesuaikan, contoh titik koma pada kutipan yang sah dibersihkan.
- `examples/shp-contoh.md`: titik dua dan titik koma yang menjadi perekat argumen diubah menjadi
  kalimat dengan konjungsi atau dipecah. Pemerincian daftar dan label tetap.
- `scripts/uji-pola.py`: menghitung tujuh angka. Angka ketujuh, `pola34`, adalah jumlah titik koma
  di badan argumen ditambah titik dua yang diikuti klausa berpredikat, bukan pemerincian daftar.
- `README.md` dan `PANDUAN.md`: versi, prinsip tanda baca, butir pemeriksaan manusia.

### Pengujian

- `uji-pola.py` pada `examples/shp-contoh.md`: `pola29=0 pola30=0 karena_itu=0 disebabkan_karena=0
  pola32=0 pola33=0 pola34=0`, kode keluar 0.
- `uji-pola.py` pada naskah SHP lima BUMD sebelum penyuntingan: `pola34=46`. Pola terdeteksi pada
  naskah nyata, bukan hanya pada contoh.
- `uji-pola.py` pada `examples/bahan-contoh.md` tetap menghasilkan `pola33=1` (frasa "matriks
  temuan" pada bahan mentah) dan `pola34=4`; berkas itu bahan, bukan naskah SHP, sehingga tidak
  dijadikan patokan kelulusan.
- Naskah SHP lima BUMD belum disunting pada versi ini; penyuntingan naskah menyusul setelah skill
  diperbarui.

## 1.4.0

Pola 33: dokumen bahan tidak disebut sebagai sumber; rujukan hanya untuk dokumen kriteria,
argumen, dan dokumen objek.

### Temuan: naskah menyebut LHP dan nomor dokumen bahan

Naskah SHP lintas lima BUMD menyebut nomor dan nama dokumen bahan yang disintesis: nomor LHP
empat kali, Notisi tiga kali, serta satu paragraf daftar dokumen lengkap dengan nomor dan tanggal.
Pembaca tidak memerlukan nomor dokumen bahan untuk menilai kebenaran klaim, dan naskah menjadi
tergantung pada dokumen yang tidak dapat dibuka pembaca. Sumber dokumen adalah dasar bukti; kutipan
ke dokumen itu berada di berkas kerja penyusun, bukan di naskah.

### Aturan baru

**33. Penyebutan dokumen bahan sebagai sumber.** LHP, notisi, kertas kerja, matriks temuan, ringkasan
internal, dan bahan paparan dari penugasan yang sama tidak disebut nama, nomor, judul, tanggal, atau
nama berkasnya di naskah, termasuk Ringkasan Eksekutif, catatan batas, dan rekomendasi. Temuan dan
angka ditulis langsung; bila asal penilaian perlu dinyatakan, sebut jenis penilaian dan tahun buku
yang dinilai. Dokumen yang boleh disebut hanya dokumen rujukan kriteria atau argumen (peraturan,
standar, kajian) dan dokumen objek yang dinilai (Pedoman Manajemen Risiko, RKAP, laporan tahunan).

Aturan ditambahkan sebagai aturan isi kedelapan pada `SKILL.md`, pola 33 pada
`references/pola-bahasa.md`, bagian sitasi `references/bukti-dan-keyakinan.md`, serta selaraskan pada
`references/mesin-benang.md` (sumber dicatat untuk berkas kerja) dan `references/mutu-argumen.md`
(asal angka tidak menyebut dokumen bahan). Pola 30, pola 32, dan daftar periksa disesuaikan.

### Skrip `scripts/uji-pola.py`

Sekarang menghitung enam angka; angka keenam `pola33` menghitung kemunculan `LHP`, `Notisi`,
`Kertas Kerja`, `Matriks Temuan`, `Laporan Hasil Evaluasi/Penilaian/Pemeriksaan/Audit`, nomor
`PE.xx.xx/LHP`, dan nama berkas `.doc`/`.docx`/`.pdf`/`.xlsx` pada prosa badan naskah. Nama instrumen
seperti Risk Maturity Index tidak dihitung.

### Pengujian

- `uji-pola.py` pada `examples/shp-contoh.md`: keenam angka nol, kode keluar 0. Pada
  `examples/bahan-contoh.md` pola 33 mendeteksi frasa "matriks temuan" pada bahan mentah (bukan
  naskah SHP), sebagaimana mestinya.
- `uji-pola.py` pada naskah SHP lima BUMD yang disunting ulang: keenam angka nol setelah rujukan dokumen bahan dihapus.


## 1.3.0

Lapisan humanizer-id menggantikan rujukan humanizer berbahasa Inggris, dengan penyelesaian
pertentangan kaidah terhadap aturan SHP.

### Apa yang berubah

Skill ini sebelumnya hanya menyebut humanizer dalam CHANGELOG dan satu kalimat di
`references/pola-bahasa.md` (pola 16). Tidak ada implementasi humanizer yang tertanam sebagai berkas.
Sekarang lapisan penyuntingan prosa diambil dari skill `humanizer-id` versi 1.0.0 (MIT,
adapted_from humanizer 4.0.0) yang ada di mesin, dan disalin ke `references/humanizer-id/`:

| Berkas | Isi |
|---|---|
| `humanizer-id.md` | pola tulisan AI §1–§32, urutan prioritas, cara bekerja |
| `pola-ai.md` | katalog P-01 sampai P-40 dengan pasangan sebelum/sesudah |
| `kaidah-eyd.md` | EYD V dan KBBI (§27–§32) |
| `kamus-frasa.md` | frasa klise dan penggantinya |

Salinan hanya diubah pada jalur rujukan dan catatan urutan prioritas. Isi kaidahnya tidak diubah.

### Penyelesaian pertentangan kaidah

`humanizer-id` bekerja dengan menurunkan formalitas, sedangkan SHP menuntut register analitis formal,
penanda keyakinan, dan bentuk baku. Sebelas titik pertentangan dipetakan pada tabel baru di
`references/pola-bahasa.md` bagian "Lapisan humanizer-id dan aturan yang berlaku". Urutan yang
mengikat:

1. aturan isi dan bentuk baku SHP lebih dahulu;
2. sampel tulisan penulis, bila ada;
3. kaidah EYD V dan KBBI;
4. gerbang register formal analitis;
5. pola humanizer-id §1–§32.

Pertentangan yang diselesaikan antara lain: P-26 menyarankan "punya" untuk "memiliki" (pada SHP
register formal menang), P-28 mengatur kapital judul (empat unsur baku tidak diubah), §9 dan §23
melarang kualifikasi serta pernyataan batas pengetahuan (pada SHP batas evaluasi dan penanda
keyakinan adalah isi, dipertahankan), §11 soal pasif (verba.md lebih ketat: pasif tanpa pelaku
diperbaiki), P-23 soal "yang menunjukkan bahwa" (pola 24 dan 31 membedakan ekor tempelan dari
simpulan berbasis angka), P-39 soal "pada tingkat" (kamus frasa sendiri melarang penukaran mekanis,
pemakaian harfiah seperti "pada tingkat sarana" dipertahankan).

### Perubahan pada berkas lain

- `SKILL.md`: versi 1.3.0; langkah lintasan kedua menyebut lapisan humanizer-id dan urutan
  prioritasnya; daftar berkas rujukan ditambah.
- `references/pola-bahasa.md`: bagian "Lapisan humanizer-id dan aturan yang berlaku"; pola 14
  menaut ke `humanizer-id.md` §8; satu sebutan "humanizer" diganti "humanizer-id".
- `examples/shp-contoh.md`: dua pelanggaran humanizer-id diperbaiki — keterangan "yang menunjukkan
  bahwa" dipecah menjadi kalimat sendiri, dan "memfasilitasi" diganti "menetapkan".
- `examples/bahan-contoh.md`: lima kemunculan "mencatat" (pola 32) dibersihkan. Pada 1.2.0 berkas
  ini sengaja dibiarkan; CONTRIBUTING mewajibkan `uji-pola.py` nol pada seluruh berkas `examples/`,
  jadi kewajiban itu dipenuhi sekarang.
- `README.md` dan `PANDUAN.md`: daftar isi repo dan versi diperbarui.

### Pengujian

- `scripts/uji-pola.py` pada `examples/shp-contoh.md`: kelima angka nol, kode keluar 0.
- Audit contoh terhadap katalog P-01 sampai P-40: dua temuan (P-23, P-20), keduanya diperbaiki.
  Sisa kemunculan "pada tingkat" adalah pemakaian harfiah yang dikecualikan pada tabel pertentangan,
  dan huruf tebal pada Rekomendasi adalah penanda aktor, bukan hiasan (pola 8).
- `scripts/uji-pola.py` pada `examples/bahan-contoh.md`: kelima angka nol setelah pembersihan.
- Audit contoh terhadap kaidah EYD: tidak ada temuan setelah perbaikan.
- Salinan humanizer-id diperiksa ulang: tidak ada rujukan `SKILL.md` yang tertinggal; seluruh jalur
  menunjuk berkas di folder yang sama atau ke `../pola-bahasa.md`.

## 1.2.0

Pola 32: verba atribusi yang menggeser pelaku penilaian, dan pembersihan verba "mencatat" dari contoh.

### Temuan: penggunaan "mencatat" yang tidak lazim dan menggeser pelaku

Satu naskah SHP nyata atas lima BUMD memakai "mencatat" lima kali dalam 2.525 kata (2,0 per 1.000
kata), lebih tinggi daripada contoh skill sendiri (1,7 per 1.000 kata). Bentuknya selalu sama: entitas
objek dijadikan subjek yang "mencatat" angka atau Fase hasil evaluasi.

> Bergeser: PAM Jaya mencatat parameter eskalasi pada Fase 1.
>
> Langsung: Parameter eskalasi PAM Jaya berada pada Fase 1.

Pelakunya bergeser dari penilai (BPKP) kepada objek yang dinilai, seolah entitas itu mencatat
penilaiannya sendiri. Verba itu juga tidak lazim pada laporan resmi: kelima dokumen bahan hanya memuat
"mencatat" dua kali, sedangkan "memuat" 141 kali, "melaporkan" 27 kali, dan "menunjukkan" 25 kali.

### Penyebab yang ditelusuri

Pola ini bukan dari bahan, melainkan dari contoh di dalam skill. `references/prosa.md` memuat kalimat
contoh "Satu kabupaten menetapkan tarif Rp12.000 dan mencatat pemungutan 71,3%" dua kali, dan
`examples/shp-contoh.md` memakai "mencatat" empat kali. Contoh mengalahkan larangan, dan contoh itu
lolos dari audit contoh yang diwajibkan skill ini sendiri.

### Pola baru

**32. Verba atribusi yang menggeser pelaku penilaian.** "Mencatat", "mencatatkan", dan "memperlihatkan"
tidak dipakai untuk mengatribusikan angka atau Fase temuan kepada entitas objek. Tulis keadaan
entitasnya langsung. Yang tetap sah: "mencatat" sebagai tindakan nyata entitas (mencatat transaksi),
dan "melaporkan" untuk tindakan pelaporan yang benar-benar dilakukan entitas.

Aturannya ditambahkan pada `references/pola-bahasa.md` (pola 32), `references/verba.md` (bagian 10),
dan `SKILL.md` (lintasan kedua dan daftar berkas rujukan).

### Skrip `scripts/uji-pola.py`

Sekarang menghitung lima angka; angka kelima adalah `pola32`, jumlah kemunculan "mencatat" dan
"mencatatkan" pada prosa badan naskah. Baris tabel, judul, dan bagian rekomendasi tidak dihitung.
Kode keluar tetap 1 bila ada temuan.

### Perbaikan contoh

Empat kemunculan "mencatat" pada `examples/shp-contoh.md` dan dua pada `references/prosa.md` diganti
bentuk yang menyatakan keadaan atau hasil langsung ("menyebut", "mencapai", "memiliki", "memperoleh").
`examples/bahan-contoh.md` dibiarkan karena itu bahan mentah yang meniru dokumen sumber, bukan contoh
prosa SHP.

### Pengujian

- `uji-pola.py` pada `examples/shp-contoh.md` dan `examples/bahan-contoh.md`: kelima angka nol, kode
  keluar 0.
- `uji-pola.py` pada naskah SHP sumber: `pola32=0` setelah lima kemunculan diperbaiki.
- Uji positif: kalimat "PAM Jaya mencatat parameter eskalasi pada Fase 1. JAKPRO mencatatkan 15
  pegawai." menghasilkan `pola32=2` dan kode keluar 1.

## 1.1.1

Skrip pemeriksa mekanis, dan perbaikan satu contoh yang melanggar aturan sendiri.

### Skrip `scripts/uji-pola.py`

Tiga pola pada versi 1.1.0 sebelumnya hanya dapat diperiksa dengan mata. Sekarang ketiganya dapat
dihitung mesin:

| Pola | Yang dihitung |
|---|---|
| 29 | paragraf yang dibuka kata tunjuk tanpa menyebut objeknya |
| 30 | sebutan umum yang menggantikan nama pihak, unit, atau dokumen |
| 31 | "karena itu" yang arahnya tidak terbaca, dan bentuk tidak baku "disebabkan karena" |

Skrip memakai pustaka standar Python saja, mengeluarkan satu baris berisi empat angka, dan keluar
dengan kode 1 bila ada temuan, sehingga dapat dipakai sebagai penjaga sebelum naskah diserahkan.

Dua keputusan yang perlu dicatat:

**Sebutan umum diperiksa tanpa membedakan huruf besar dan kecil.** Versi pertama skrip hanya mengenali
huruf kecil, sehingga "Perusahaan" pada awal kalimat lolos. Setelah diperbaiki, jumlah temuan pada
naskah uji kembali sesuai dengan hitungan manual.

**Nama resmi disaring dari bentuknya, bukan dari daftarnya.** Kata umum yang menjadi bagian nama tidak
dihitung. Pengenalannya memakai dua tanda: kata yang diperiksa berhuruf besar dan didahului sekurangnya
dua kata berhuruf besar lain, atau didahului singkatan bentuk usaha seperti PT, CV, atau UD. Cara ini
membuat skrip tetap berlaku pada dokumen apa pun tanpa memuat daftar nama yang harus diperbarui.

### Contoh di dalam skill yang melanggar aturannya sendiri

Skrip menemukan satu paragraf pada `examples/shp-contoh.md` yang dibuka dengan "Keadaan itu" — pola 29.
Contoh itu diperbaiki, bukan aturannya yang dilonggarkan, sesuai aturan audit contoh pada
[pola bahasa](references/pola-bahasa.md).

Ini bukan kejadian pertama pada skill ini: contoh yang gagal tetapi dibiarkan akan mengajarkan
pelanggaran kepada setiap pembaca berikutnya. Karena itu skrip ini juga dijalankan pada berkas
`examples/` sebelum versi diterbitkan.

### Sanitasi contoh

Contoh pada pola 29 dan 30 sebelumnya memuat nama badan, nama lembaga penilai, dan nama unit kerja dari
satu objek tertentu. Skill ini dipakai lintas objek, sehingga contoh yang menyebut satu objek membuat
pembaca mengira bentuk itu hanya berlaku bagi objek tersebut, dan membawa nama pihak yang tidak
berkepentingan ke dalam naskah lain.

Contoh itu diganti bentuk umum: peran pihak, unit, dan dokumen dijelaskan sebagai aturan penamaan tanpa
menyebut nama. Aturan penamaannya tidak berubah.

## 1.1.0

Pola rujukan, aturan tabel lintas benang, dan verifikasi asal angka. Dirumuskan dari satu pekerjaan
SHP nyata pada sebuah BUMN karya berjangka lima tahun, setelah naskah versi sebelumnya dinyatakan
mekanis dan memutus konteks oleh penggunanya.

### Temuan: naskah benar per kalimat, tetapi memutus konteks antarparagraf

Naskah uji memenuhi hampir seluruh aturan versi 1.0.3: rata-rata 21,8 kata per kalimat, kata mubazir
3,9 per 1000, nol pola kontras. Yang gagal adalah hal yang tidak diukur aturan mana pun: setiap
paragraf dibuka dengan kata tunjuk yang menggantikan objek yang baru disebut paragraf sebelumnya.

> Ketiadaan itu tidak berasal dari batas kosakata dokumen.

Kalimat itu benar, pendek, dan tidak dapat dibaca sendiri. Pada naskah 40 halaman dengan tabel di
antara paragraf, pembaca harus naik satu paragraf setiap kali. Dua puluh tujuh pembuka paragraf pada
naskah uji diperiksa dan diperbaiki atas temuan ini.

### Pola baru

- **Pola 29, rujukan tidak langsung yang memutus konteks.** Uji: tutup paragraf sebelumnya, lalu baca
  paragraf ini. Bila objeknya tidak dapat disebut, ganti kata tunjuk dengan nama objeknya.
- **Pola 30, sebutan umum yang menggantikan nama pihak, unit, atau dokumen.** "Perusahaan", "asesor",
  "unit pengawasan", "laporan tersebut" diganti nama. Dokumen disebut beserta penerbitnya.
- **Pola 31, sebab-akibat yang diselipkan sebagai keterangan.** "Karena itu" ambigu: dapat berarti
  "oleh sebab itu" dan dapat berarti "karena hal itu". Arahnya wajib ditulis eksplisit, dan bentuknya
  mengikuti sifat kalimat: "menyebabkan" untuk akibat, "disebabkan oleh" untuk sebab, "menunjukkan
  bahwa" untuk simpulan.

### Temuan tambahan: tiga arah sebab-akibat yang tertukar

Pada naskah uji ditemukan sebelas pemakaian "karena itu", dan setelah dipilah ternyata terbelah dua
arah: enam menerangkan akibat, lima menerangkan sebab. Frasa yang sama dipakai untuk arah berlawanan,
sehingga pembaca tidak dapat memastikan yang mana.

Satu temuan lanjutan yang lebih halus: tidak semua kalimat itu benar-benar kausal. Sebagian adalah
simpulan atau penalaran. Memaksakan "menyebabkan" pada kalimat semacam itu menghasilkan kalimat yang
salah bentuk, misalnya "Hal ini menyebabkan penurunan kinerja telah terdeteksi", padahal mendeteksi
bukan akibat. Karena itu pola 31 menyediakan tiga bentuk, bukan satu, dan ketiganya tidak boleh
diseragamkan.

Ditetapkan juga bentuk baku **"disebabkan oleh"**, bukan "disebabkan karena", karena keduanya
sama-sama menandai sebab sehingga pemakaian bersama adalah pemborosan.

Batas "karena itu" dipertajam: boleh dipakai hanya bila arah sebab-akibatnya sudah jelas dari kalimat
sebelumnya. Bila kalimat sebelumnya dipisahkan tabel, atau memuat lebih dari satu keadaan, arahnya
tidak lagi terbaca dan bentuk eksplisit wajib dipakai.

### Aturan isi ketujuh

**Sebut nama pihak.** Aturan ini ditambahkan pada daftar yang tidak ditawar, karena penamaan bukan
soal gaya: pihak yang akan dimintai pertanggungjawaban harus dapat dikenali dari kalimatnya. Jabatan
pada rekomendasi wajib memakai jabatan yang ada pada dokumen objek, bukan jabatan yang wajar menurut
struktur umum, karena jabatan yang dikarang membuat rekomendasi tidak dapat disampaikan.

### Pengecualian pada bahasa efektif

Tanpa pengecualian, aturan bahasa efektif dipakai untuk membatalkan pola 29 dan 30. Ditambahkan bagian
"Kejelasan rujukan mendahului keringkasan": penggantian kata tunjuk dengan nama objek yang menambah
lima sampai sepuluh kata bukan kemubaziran. Yang diukur tetap daftar tertutup kata mubazir, bukan
pengulangan nama pihak.

Pada naskah uji, rata-rata kata per kalimat naik dari 21,8 pada naskah mentah menjadi 24,2 setelah
seluruh perbaikan diterapkan, dan itu disengaja.

### Tabel: dipindai untuk seluruh benang

Versi sebelumnya hanya mengatur kapan tabel boleh dipakai. Yang kurang adalah kewajiban memeriksa.
Ditambahkan: setelah semua benang selesai, periksa setiap benang dengan satu pertanyaan, adakah deret
angka yang lebih cepat dibaca sebagai tabel. Syaratnya longgar, yaitu tiga nilai atau lebih pada satu
dimensi pembanding.

Pada naskah uji, jumlah tabel naik dari 6 pada empat benang pertama menjadi 17 pada seluruh sebelas
benang. Efek sampingnya sesuai harapan: badan naskah berhenti membaca angka dan mulai menjelaskan
artinya.

Ditambahkan juga peringatan bahwa tabel tidak menggantikan penalaran. Benang yang seluruh isinya
menjadi tabel berarti argumennya belum ditulis.

### Verifikasi asal angka

Ditemukan kesalahan yang bertahan pada dua versi naskah: deret skor tata kelola disusun dari dua
instrumen berbeda, dan angka pertama deret itu sebenarnya milik instrumen yang lain. Kekeliruan itu
lolos karena kedua instrumen kebetulan menghasilkan angka berdekatan.

Ditambahkan pada [bukti dan keyakinan](references/bukti-dan-keyakinan.md) sebagai butir kelima
normalisasi: **instrumen dan tahun buku**. Ujinya, untuk setiap deret angka lintas tahun sebutkan nama
instrumen, penerbit, dan tahun buku yang dinilai. Bila ketiganya tidak dapat disebut, deret itu belum
boleh dipakai.

Sebab kedua yang ditemukan: laporan penilaian berjudul tahun X dapat menilai tahun buku X-1. Bila
judul dipakai sebagai penanda tahun, seluruh deret bergeser satu tahun tanpa ada angka yang salah.

### Pemeriksaan lintas bagian bertambah dua

Dari empat menjadi enam: **rujukan antarparagraf** dan **asal angka**. Jumlah penyaring tetap tiga
belas, karena keduanya bukan penyaring argumen melainkan pemeriksaan menyeluruh atas naskah.

## 1.0.3

Tiga pola normatif dan penegasan kaitan ke depan. Dirumuskan dari riset panduan penulisan
akademik, manual audit pemerintah, dan standar pemeriksaan Indonesia.

### Temuan: bukan dua kategori, tetapi tiga

Pola sebelumnya hanya membedakan deskriptif dan normatif. Riset menunjukkan pembedaan itu kurang.
Yang benar tiga:

- Deskriptif, menyatakan keadaan yang didukung bukti. Selalu boleh.
- Evaluatif, menyatakan penyimpangan dari kriteria yang disebut. Boleh, dan justru wajib dalam
  pengawasan.
- Normatif, keharusan atau penilaian tanpa kriteria. Tidak boleh di badan argumen.

Bedanya bukan ada-tidaknya penilaian, melainkan ada-tidaknya kriteria. Panduan penulisan ilmiah
Universitas Bern menyatakan penilaian ilmiah justru diwajibkan asalkan berdasar data dan kriteria
yang dinyatakan. Kalau semua penilaian dilarang, SHP kehilangan fungsinya.

### Pola baru

- Pola 26, penilaian tanpa kriteria. Uji: sebutkan tolok ukurnya, atau ganti dengan keadaan yang
  dapat diperiksa.
- Pola 27, kata pembatas yang menyelipkan penilaian: baru, hanya, masih, semata, sekadar.
- Pola 28, keharusan di badan argumen: perlu, harus, seharusnya, semestinya, hendaknya, diharapkan.

### Pembedaan yang dipertajam setelah diuji

Versi pertama pola 27 dan 28 menandai terlalu banyak pemakaian sah. Setelah diuji pada dua naskah,
tiga pembedaan ditambahkan:

1. Kata pembatas sebelum angka adalah penilaian kuantitas dan dilarang tanpa kriteria. Kata pembatas
   sebelum kata kerja atau cakupan adalah penanda batas dan sah: pengujian hanya mencakup
   parameter mikrobiologi; verifikasi hanya dapat dilakukan atas rumah tangga yang menyanggah.
2. "belum" yang diikuti penilaian mutu dilarang (belum optimal, belum memadai). "belum" yang
   diikuti keadaan atau kemampuan dibiarkan (belum memiliki peraturan desa, belum dapat
   disimpulkan, belum cukup untuk menyimpulkan).
3. "harus" dan "seharusnya" yang menyatakan keniscayaan logis adalah bentuk reasoning yang baik dan
   sah. Ujinya: dapatkah kalimat itu dipindahkan apa adanya ke bagian rekomendasi? Bila ya, ia
   keharusan tindakan yang salah tempat.

Ditambahkan juga pengecualian: judul benang dan kalimat topik Ringkasan Eksekutif memang berupa
penilaian, dan keduanya dikecualikan. Tanpa pengecualian ini setiap judul benang melanggar aturannya
sendiri, dan aturan yang melanggar dirinya sendiri akan diabaikan seluruhnya.

### Kaitan ke depan menunjuk implikasi, bukan tindakan

Ini akar masalahnya. Aturan kaitan ke depan pada mesin benang dimaksudkan analitis, tetapi dalam
praktik paling mudah ditulis sebagai "perlu dilakukan X", sehingga aturan skill sendiri mendorong
kalimat preskriptif masuk ke badan argumen.

Aturan dipertegas: bila satu kalimat dapat dipindahkan ke bagian rekomendasi tanpa perubahan, ia
bukan kaitan ke depan melainkan rekomendasi yang salah tempat.

### Sumber yang dipakai

| Sumber | Status | Dipakai untuk |
|---|---|---|
| Miami University, Howe Center, Descriptive vs Normative Statements | Panduan universitas | Definisi dasar |
| University of York, Objective and impersonal language | Panduan universitas | Bahasa judgemental |
| Universitat Bern, Principles of Scientific Writing | Panduan pascasarjana | Penilaian wajib berbasis data dan kriteria |
| NZ Ministry of Health, Audit Report Writing Guide | Panduan audit pemerintah | Kata pembatas yang menyelipkan penilaian |
| Provincial BC, Audit Manual Ch.7 | Manual audit pemerintah | Hindari simpulan di tempat bukti |
| SPKN 2017 dan PBPK 1/2026 | Standar resmi Indonesia | Unsur temuan: kondisi, kriteria, akibat, sebab |

Ditolak: portal berita, blog pengajaran, dan situs template audit komersial.

### Hasil uji

| Naskah | Tandaan sebelum perbaikan | Setelah perbaikan |
|---|---|---|
| Iterasi 4 | 9 | 6, semuanya keniscayaan logis atau judul benang |
| Uji 2 | 5 | 0 |

Total 9 pelanggaran nyata ditemukan dan diperbaiki: empat pada iterasi 4, lima pada uji 2. Semuanya
berupa kata pembatas sebelum angka, atau keharusan tindakan di badan argumen.

Alat pemeriksa baru `alat/normatif.js` memisahkan tandaan menjadi dua tingkat: PERIKSA dan sah.
Alat ini pemeriksa awal, bukan penentu; penilaian akhir tetap pada manusia.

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
