# Pola bahasa: analitis dalam register kedinasan

Dipakai pada sapuan terakhir, dan hanya setelah [prosa](prosa.md) dijalankan. Tujuannya membuang
kalimat yang tidak menambah fakta. Tujuannya bukan memendekkan naskah formal dan bukan membuat naskah
terdengar luwes.

Baca gerbang register pada [prosa](prosa.md) lebih dahulu. Prosa analitis formal memang padat dan
beranak kalimat; kepadatan itu disengaja dan dipertahankan.

Yang dituju bukan prosa analitis yang berbunyi esai, melainkan prosa analitis yang berbunyi naskah
dinas. Karena itu ada tiga lapis yang bekerja bersama: gerbang register analitis pada
[prosa](prosa.md), lapis register kedinasan pada [kedinasan](kedinasan.md), lalu daftar pembersihan
di berkas ini dan humanizer-id. Bila ketiganya berbeda, urutan prioritas pada bagian berikut yang
menentukan.

## Lapis register kedinasan

Lapis ini mengembalikan bentuk kalimat resmi yang sebelumnya dihapus sebagai birokratis, sebanyak
sepuluh butir, dan memberi batas untuk tiap butirnya. Rinciannya ada pada tabel pelonggaran K1 sampai
K10 di [kedinasan](kedinasan.md). Yang perlu diingat di berkas ini:

- Pembuka formula seperti "Hasil pengawasan menunjukkan bahwa ..." sah sebagai kalimat pertama benang,
  satu per benang, asal kalimatnya memuat klaim. Pola 1 mengatur pembuka upacara tanpa isi, bukan
  pembuka formula yang membawa klaim.
- Dua "bahwa" dalam satu kalimat sah; tiga dilarang (pola 35).
- "Tersebut" dan "dimaksud" sah di dalam kalimat bila rujukannya tunggal dan disebut di kalimat itu
  atau kalimat sebelumnya. Pola 29 tetap melarang kata tunjuk pada awal paragraf.
- Pasif impersonal sah pada kalimat lingkup, penilaian umum, batas, dan rekomendasi. `verba.md` §4
  tetap melarang pasif yang menyembunyikan pelaku bernama.
- "Oleh karena itu", "dengan demikian", "selain itu", "lebih lanjut", "dalam rangka" + nomina
  kegiatan, "sehubungan dengan" + hal konkret, dan "dalam hal" + klausa syarat kembali sah, dengan
  batas satu per benang.
- "Berdasarkan uraian tersebut, dapat disimpulkan bahwa ..." sah sekali dalam naskah dan wajib
  membawa vonis baru.
- Basa-basi kedinasan tanpa isi tetap dilarang dan dihitung pola 36: "adapun", "perlu kami sampaikan",
  "sehubungan dengan hal tersebut", "dalam hal ini", "pada saat ini", "adalah merupakan",
  "dalam rangka untuk", "agar supaya", "seperti misalnya", "demikian disampaikan", "atas
  perhatiannya".

## Lapisan humanizer-id dan aturan yang berlaku

Mulai versi 1.3.0, pola tulisan AI berbahasa Indonesia diambil dari skill `humanizer-id` (folder
`humanizer-id/` di samping berkas ini), menggantikan rujukan humanizer berbahasa Inggris. Salinan
penuh ada di folder itu: `humanizer-id.md`, `pola-ai.md` (P-01 sampai P-40), `kaidah-eyd.md`, dan
`kamus-frasa.md`. Isi kaidahnya tidak diubah; hanya jalur rujukannya yang disesuaikan.

Lapisan ini diterapkan pada lintasan kedua, sesudah pola 1 sampai 54. Keduanya bekerja pada tingkat
berbeda: pola 1–54 mengatur bentuk khas naskah pengawasan (rincian, arah sebab-akibat, nama pihak,
penilaian berkriteria), sedangkan humanizer-id mengatur ciri prosa mesin yang umum (kontras hiasan,
penutup berulang, triad, ejaan).

### Urutan prioritas

1. **Aturan isi dan bentuk baku SHP di `SKILL.md` mengikat lebih dahulu.** Angka, penyebut, nama,
   batas, AREL, dan empat unsur baku tidak boleh diubah oleh lapisan humanizer-id.
2. **Sampel tulisan penulis, atau pedoman gaya selingkung instansi, menang atas lapis kedinasan dan
   atas pola gaya humanizer.**
3. **Kaidah EYD V dan KBBI pada `kaidah-eyd.md` (§27–§32) mengikat** untuk ejaan dan bentuk kata,
   termasuk tabel penulisan permukaan pada `kedinasan.md` §6.
4. **Lapis register kedinasan (`kedinasan.md`) berlaku sesudah EYD V dan sebelum gerbang register
   analitis.** Pelonggaran K1 sampai K10 hanya berlaku sejauh dinyatakan di situ.
5. **Gerbang register formal analitis (`prosa.md`) mengalahkan pola humanizer-id yang menurunkan
   formalitas.** Contoh: P-26 menyarankan "punya" untuk "memiliki"; pada SHP "punya" tidak dipakai.
6. **Pola humanizer-id §1–§26 dan pola bahasa 1 sampai 54 berlaku bersama.** Bila keduanya berbeda,
   pakai aturan yang lebih ketat; penyelesaian tiap titik ada pada tabel berikut.

### Penyelesaian pertentangan

| Titik | Aturan humanizer-id | Aturan SHP | Yang berlaku |
|---|---|---|---|
| Kontras "bukan X, melainkan Y" | §1 mengizinkan bila separuh negatif mengoreksi keyakinan pembaca | Pola 17 mewajibkan penyingkiran alternatif ditunjukkan bukti | SHP lebih ketat: bukti penyingkiran wajib ada di dekatnya |
| "yang menunjukkan bahwa" | P-23 melarang keterangan dangkal | Pola 24 membedakan ekor tempelan dari simpulan; pola 31 mengizinkan bila subjeknya angka | Ekor tempelan dilarang; "angka menunjukkan bahwa ..." yang terbukti tetap sah |
| Kalimat pasif di- | §11: "jangan diburu" | `verba.md` §4: pasif tanpa pelaku yang jelas diperbaiki | Pasif dengan pelaku jelas sah; yang menyembunyikan pelaku diperbaiki |
| "memiliki", "adalah", "terdapat" | P-26 menyarankan "punya", "ialah", "ada" | Register formal analitis memakai "memiliki" dan "adalah" | Register SHP menang; hanya tumpukan "merupakan" yang dibersihkan (pola 9) |
| Judul | P-28: kapital hanya kata pertama | Empat unsur baku memakai kapital tetap | "SINTESA HASIL PENGAWASAN (SHP)", "Ringkasan Eksekutif", "Rekomendasi Strategis" tidak diubah; judul benang mengikuti EYD |
| Tanda pisah | §8 melarang em dash dan en dash | Pola 14 sama | Tidak ada pertentangan; rentang tanggal tetap menurut EYD |
| Batas dan kualifikasi | §9 melarang kualifikasi bertumpuk; §23 melarang "sejauh pengetahuan saya" | Batas evaluasi dan penanda keyakinan adalah isi | Penanda keyakinan dan batas evaluasi SHP dipertahankan; yang dilarang hanya basa-basi tanpa isi |
| "pada tingkat" | P-39 mencantumkan sebagai kalke | Dipakai harfiah ("pada tingkat sarana") | Jangan diganti mekanis; kamus frasa sendiri melarang penukaran mekanis |
| Huruf tebal | P-27: buang tebal hiasan | Pola 8: larang label tebal di awal paragraf | Sama. Tebal pengelompokan aktor pada Rekomendasi Strategis adalah penanda struktur, bukan hiasan |
| Istilah asing | §27: istilah asing dimiringkan | Pola 13: istilah teknis lazim tidak diterjemahkan | Istilah teknis yang lazim pada bahan ditulis apa adanya; istilah asing yang belum lazim dimiringkan sekali |
| "pembaca yang salah" | §26 mengatur balasan chat | Badan SHP berdiri sendiri | §26 tidak berlaku pada badan naskah |
| Pembuka formula | Pola 1 melarang pembuka yang mengumumkan | `kedinasan.md` K1 mengizinkan "Hasil pengawasan menunjukkan bahwa ..." | Satu per benang, wajib memuat klaim; kalimat tanpa isi tetap dilarang |
| Pasif impersonal | `verba.md` §4 memperbaiki pasif tanpa pelaku | `kedinasan.md` K4 mengizinkan pada kalimat lingkup, penilaian umum, batas, rekomendasi | Pelaku bernama yang diketahui tetap tidak boleh disembunyikan |
| "Bahwa" berlapis | Pola bahasa memecah kalimat bertingkat | `kedinasan.md` K2 mengizinkan dua "bahwa" | Tiga "bahwa" dalam satu kalimat dilarang (pola 35) |
| "Tersebut", "dimaksud" | Pola 29 dan 30 melarang kata tunjuk | `kedinasan.md` K3 mengizinkan di dalam kalimat | Tetap dilarang membuka paragraf; rujukan wajib tunggal dan bukan argumen (pola 29, 30, 37) |
| "Itu", "hal itu", "keduanya" | P-15: "Hal ini" tanpa rujukan jelas | Pola 37 melarang rujukan pendek ke argumen | Larangan berlaku pada setiap kalimat, bukan hanya pembuka paragraf |
| Nominalisasi | Dikurangi | `kedinasan.md` K5 mengizinkan sebagai subjek atau objek | Tidak berlapis; "melakukan penyusunan" tetap dilarang |
| "Dalam rangka", "sehubungan dengan", "dalam hal" | Daftar mubazir | `kedinasan.md` K8 dan K9 mengizinkan dengan syarat | "Dalam rangka untuk" dan "sehubungan dengan hal tersebut" tetap dilarang (pola 36) |
| "Oleh karena itu", "dengan demikian", "selain itu" | Kamus frasa menghapus bila berulang | `kedinasan.md` K6 mengizinkan bila hubungan logisnya nyata | Satu per benang, tidak dua berurutan |
| Penutup simpulan | Pola 16 melarang penutup yang mengulang | `kedinasan.md` K7 mengizinkan sekali dalam naskah | Wajib membawa vonis baru |
| "Kami" | Tidak diatur | `kedinasan.md` K10 mengizinkan pada pengantar rekomendasi | Tidak di badan temuan; "kita" dan "Anda" tidak dipakai |

## Yang dimaksud bahasa analitis

Enam ciri ini dapat diperiksa, bukan soal selera.

**Klaim di depan.** Kalimat pertama paragraf menyatakan hal yang disimpulkan. Latar belakang
menyusul hanya bila memang diperlukan untuk memahami klaim.

> Basa-basi birokratis: Adapun terkait dengan pelaksanaan pembinaan sarana, dapat disampaikan bahwa
> terdapat beberapa hal yang perlu menjadi perhatian bersama.
>
> Analitis dalam register kedinasan: Dari 1.102 kelompok pengelola yang dibentuk, 359 sudah tidak
> aktif pada akhir 2025.

**Angka membawa pembanding atau ambang.** Angka tanpa pembanding tidak memberi tahu apa pun.

> Tanpa pembanding: realisasi penyaluran mencapai 560.541.480 kg.
>
> Dengan pembanding: realisasi 560.541.480 kg atau 67,70% dari target 828.000.000 kg.

**Satu gagasan per paragraf.** Bila paragraf memuat dua gagasan yang tidak berhubungan, pecah.

**Pelaku jelas.** Kalimat aktif dengan subjek yang dapat disebut. Bila pelakunya memang tidak
diketahui, tulis bahwa tidak diketahui, jangan sembunyikan di balik bentuk pasif.

> Menyembunyikan: telah dilakukan upaya perbaikan terhadap mekanisme penyaluran.
>
> Menyatakan: kabupaten memperbaiki mekanisme penyaluran pada 2025, tetapi data penerima belum
> diperbarui.

**Nominalisasi dikurangi.** Rangkaian kata benda abstrak diganti tindakan yang dapat dibayangkan.

> Nominalisasi: penguatan koordinasi dan optimalisasi pemanfaatan sarana prasarana logistik.
>
> Tindakan: pemerintah daerah belum menetapkan siapa yang memelihara lumbung pangan setelah
> aset diserahkan.

**Penilaian dinyatakan, bukan disamarkan.** Kalimat yang bermaksud menilai tetapi memakai bentuk
deskriptif membingungkan pembaca.

## Penyakit khas naskah Indonesia formal

Daftar ini disusun untuk naskah pengawasan berbahasa Indonesia. Sebagian besar berasal dari pola
umum tulisan mesin, diterjemahkan ke kebiasaan birokrasi Indonesia.

### Cukup sekali lihat

**1. Pembuka upacara dan penanda panggung.** Dua register, satu fungsi: mengumumkan bahwa sesuatu akan
disampaikan, bukan menyampaikannya. Tidak menambah fakta. Mulai dari kondisinya.

Bukan keluarga ini: pembuka formula yang kalimatnya sendiri memuat klaim, seperti "Hasil pengawasan
menunjukkan bahwa ...". Itu diatur lapis kedinasan K1 pada [kedinasan](kedinasan.md).

Register formal: "Dalam rangka", "Adapun terkait dengan", "Sebagaimana kita ketahui", "Dalam
konteks", "Sehubungan dengan hal tersebut di atas", "Perlu kiranya disampaikan bahwa".

Register santai: "Rantainya berjalan begini", "Rantainya berjalan sebagai berikut", "Alurnya seperti
ini", "Mari kita lihat", "Berikut ini", "Dapat digambarkan bahwa", "Perlu diketahui bahwa".

Register santai paling sering lolos karena daftar contoh yang biasa dipakai seluruhnya formal,
padahal fungsinya identik. Keduanya diperiksa dengan pertanyaan yang sama: **dapatkah kalimat ini
dihapus tanpa kehilangan isi?** Bila ya, hapus.

Bentuk lain yang termasuk keluarga ini: kalimat yang menceritakan keadaan normal sebelum sampai pada
penyimpangan ("Sarana dibangun, dioperasikan, lalu pekerjaan berakhir"). Pembaca tidak memperoleh
langkah baru dari kalimat itu, dan diagnosis seharusnya masuk di titik penyimpangan.

**2. Penutup yang mengulang.** "Dengan demikian dapat disimpulkan bahwa..." yang isinya
mengulang kalimat sebelumnya dengan kata lain. Simpulan harus menambah tingkat abstraksi, bukan
mengulang. Bentuk resminya "Berdasarkan uraian tersebut, dapat disimpulkan bahwa ..." sah sekali dalam
naskah asal membawa vonis baru (kedinasan K7).

**3. Pembanding bukan-X-tetapi-Y.** "Bukan hanya soal anggaran, tetapi juga soal koordinasi."
Sebutkan keduanya langsung, atau pilih yang benar-benar menjadi sebab.

**4. Penggelembungan.** "Sangat krusial", "memegang peranan penting", "menjadi fondasi utama",
"prasyarat kunci", "tantangan serius" pada fakta biasa. Ganti dengan akibat yang terukur.

**5. Deret tiga yang dipaksakan.** Tiga sifat, tiga komponen, tiga tantangan yang dirangkai
agar terdengar lengkap. Periksa apakah tiap butir menambah hal berbeda. Bila tidak, potong.

**6. Klaim tanpa penyebut.** "Sebagian besar", "beberapa daerah", "cukup signifikan", "masih
rendah". Ganti angka, atau hapus.

**7. Meta-dokumen.** "Tabel di bawah ini menunjukkan", "sebagaimana diuraikan pada bagian
sebelumnya", "pada bagian ini akan dibahas". Pembaca melihat tabelnya. Satu keterangan tata
letak boleh, satu kali, bila memang tidak dapat disimpulkan dari tampilan.

**8. Label tebal di awal paragraf.** "**Keputusan yang diminta.**" atau "**Temuan.**" mengubah
naskah menjadi daftar isian dan memutus alur. Tulis sebagai kalimat.

### Perlu ditemani pola lain

**9. Kata pengisi.** "Merupakan" yang dapat diganti "adalah" atau dihilangkan; "bertujuan untuk"
menjadi "untuk"; "dalam rangka" menjadi "untuk"; "diharapkan dapat" dihapus; "sebagaimana
mestinya", "secara optimal", "semaksimal mungkin", "secara berkelanjutan" tanpa isi;
"mendukung" tanpa objek; "berbagai" tanpa daftar.

**10. Pembuka seragam.** Setiap paragraf dibuka dengan "Selain itu", "Namun demikian", "Seiring dengan",
"Secara keseluruhan", "Kemudian". Satu kemunculan bukan masalah. Enam kali dalam sepuluh
halaman adalah pola.

**11. Rantai "yang" lebih dari dua** dalam satu kalimat. Pecah kalimatnya.

**12. Anafora struktural.** Beberapa paragraf berurutan dibuka dengan kerangka sama, misalnya
"Variabel X menunjukkan bahwa" untuk setiap variabel. Ubah pembukaannya, atau jadikan tabel bila
isinya memang sejajar.

**13. Campur bahasa yang tidak disengaja.** Istilah asing yang sudah lazim dipakai bidangnya
(outcome, dashboard, supply chain) tidak perlu diterjemahkan. Kata Inggris yang menyelip di
tengah kalimat Indonesia tanpa alasan perlu diganti.

**14. Tanda pisah panjang.** Jarang dipakai pada naskah Indonesia formal. Bila muncul, ganti
dengan koma, titik dua, atau titik. Aturan yang sama ada pada `humanizer-id.md` §8; larangan ini
kalah oleh sampel tulisan penulis dan tidak menyentuh tanda pisah rentang.

## Pola tingkat bagian: penyebab utama rasa mekanis

Pola tingkat kalimat mudah terlihat dan mudah dibersihkan. Yang membuat naskah terasa mekanis
justru pola tingkat bagian, dan itu paling sering lolos karena setiap kalimat terlihat benar saat
dibaca sendiri.

**15. Bentuk bagian yang seragam.** Semua bagian dibuka dengan cara sama, disusun dengan urutan
unsur sama, dan ditutup dengan cara sama. Uji dengan membaca hanya kalimat pertama setiap bagian,
lalu hanya kalimat terakhir setiap bagian. Bila berpola, ubah.

**16. Penutup yang mengulang setelah setiap bagian.** Ini pola paling kuat menurut pengalaman
humanizer-id, dan paling sering muncul pada naskah pengawasan. Bentuknya bermacam: "Dari data dan
informasi di atas dapat disimpulkan bahwa...", "Dengan demikian, ...", atau kalimat yang
mengulang klaim pembuka dengan kata lain. Satu kali boleh. Setelah setiap bagian, itu hiasan.

Gejala ini sering diwarisi dari laporan sumber. Bila laporan yang menjadi bahan menutup setiap
subbagian dengan kalimat semacam itu, jangan meniru polanya. Penutup hanya perlu ada bila ia
menambah tingkat abstraksi, bukan mengulang.

**17. Pembanding bukan-X-melainkan-Y.** Bentuk ini mencakup satu keluarga, bukan satu string:
"bukan X, melainkan Y", "tidak X, tetapi Y", "tidak hanya X, tetapi juga Y", "bukan sekadar X",
"alih-alih X, Y", dan bentuk terbelah dua kalimat ("Persoalannya bukan pada X. Persoalannya pada
Y."). Bentuk terakhir paling berbahaya karena tidak tertangkap hitungan kata.

Yang diperiksa bukan jumlahnya, tetapi **apakah penyingkiran alternatifnya ditunjukkan atau hanya
dinyatakan.** Bila bukti yang menyingkirkan alternatif itu ada di dekatnya, bentuk ini boleh dipakai.
Bila tidak ada, susun ulang menurut [prosa](prosa.md) bagian "Menunjukkan, bukan menyangkal".

**18. Panjang bagian yang disamakan.** Bagian dengan bahan sedikit ditulis sepanjang bagian dengan
bahan banyak karena rasa seimbang. Ini membuat bagian tipis berisi pengulangan dan penggelembungan.
Biarkan panjangnya mengikuti bahan.

**19. Letak bukti yang selalu sama.** Angka selalu di paragraf kedua, simpulan selalu di paragraf
terakhir, pengecualian selalu di tengah. Susunan yang selalu sama membuat pembaca berhenti membaca
karena sudah tahu bentuknya.

## Pola lanjutan: varian yang lebih halus

Enam pola berikut adalah bentuk yang lebih sukar dikenali daripada pola di atas, karena permukaannya
tidak mencolok. Semuanya ditemukan pada naskah berbahasa Indonesia, bukan terjemahan dari daftar pola
berbahasa Inggris.

**20. Kontras yang dilemahkan.** "Bukan berarti", "bukan lantas", "bukan serta-merta", "tidak
lantas berarti". Ini keluarga pola 3 dan 17 dengan permukaan yang lebih halus, dan karena itu paling
sering lolos. Fungsinya sama: menyingkirkan kemungkinan yang tidak pernah diklaim.

Perlakuan sama dengan pola 17: periksa apakah penyingkiran alternatifnya ditunjukkan atau hanya
dinyatakan. "Bukan berarti pertumbuhan melambat, tetapi kualitasnya menurun" hanya sah bila ada bukti
kedua sisi.

**21. Sisa obrolan.** "Berikut adalah", "Semoga membantu", "Dapat kami sampaikan", "Sebagai
penutup", "Perlu kami tegaskan", "Demikian disampaikan". Kalimat pembuka atau penutup yang menyapa
pembaca, bukan menyampaikan isi. Naskah SHP berdiri sendiri dan tidak sedang berbicara kepada siapa
pun.

Pembuka "Dapat kami sampaikan bahwa" adalah bentuk paling sering pada naskah pemerintahan, dan ia
selalu dapat diganti dengan langsung menyebut isinya.

**22. Kewenangan pinjaman.** "Para ahli", "sejumlah pengamat", "berbagai kajian", "berbagai
penelitian menunjukkan", "menurut sumber yang berkompeten". Nama atau kewenangan dipakai sebagai
ganti apa yang sebenarnya dikatakan.

Pada naskah pengawasan, pola ini muncul sebagai "berbagai kajian menunjukkan" tanpa menyebut kajian
mana. Bila sumbernya diketahui, sebutkan. Bila tidak, hapus klaimnya. Satu sumber yang disebut lebih
kuat daripada lima yang tidak.

**23. Ucapan yang terdengar dalam.** "Pada hakikatnya", "sesungguhnya", "sejatinya", "yang
sebenarnya menjadi persoalan adalah", "inti dari persoalan ini". Kalimat yang menyatakan sedang
membuka kedalaman, padahal tidak menambah fakta. Ganti dengan klaim yang dapat diuji.

**24. Tempelan -kan dan -nya yang menggelembungkan.** "Mencerminkan bahwa", "menggambarkan
bahwa", "menandakan bahwa", "yang menunjukkan bahwa" sebagai ekor pada kalimat yang sudah selesai.

Bentuk ini menempelkan penafsiran pada fakta tanpa menyatakan penafsirannya. "Jumlah entri naik
setiap tahun, yang menunjukkan bahwa pemutakhiran hanya menambah" memuat dua hal sekaligus: fakta dan
tafsir, dengan tafsirnya disamarkan sebagai kelanjutan fakta. Pisahkan: "Jumlah entri naik setiap
tahun. Pemutakhiran hanya menambah dan tidak pernah menghapus."

Pemakaian yang sah: "menunjukkan bahwa" ketika subjeknya benar-benar angka dan yang menyusul adalah
simpulan yang sudah dibuktikan di tempat lain. Contoh sah: "Angka pengabulan 61% menunjukkan bahwa
sanggahan yang masuk umumnya benar." Di sini angkanya sendiri yang menjadi bukti.

**25. Judul bagian diulang pada kalimat pertama.** Judul bagian sudah menyatakan temuan, lalu kalimat
pertama paragraf mengulanginya sebelum sampai pada isi.

Bentuk yang dilarang adalah **pengulangan telanjang**: kalimat pertama hanya mengulang judul dengan
kata lain dan tidak membawa apa pun yang belum ada di judul. Bentuk paling sering: judul "Kanal
Sanggahan Belum Menjadi Jalur Koreksi", lalu kalimat pertama berbunyi "Kanal sanggahan belum menjadi
jalur koreksi yang berjalan." Kalimat itu hilang tanpa kerugian.

Bentuk yang sah adalah **klaim yang menyatu dengan buktinya**. Bila kalimat pertama mengulang klaim
sekaligus membawa angka, nama, atau fakta yang tidak ada di judul, ia bukan pengulangan melainkan
klaim yang dibuktikan pada kalimat yang sama. Contoh sah: judul "Tumpang tindih Manfaat Tidak
Mengikuti Tingkat Kebutuhan", lalu kalimat pertama "Sebagian besar penerima menerima lebih dari satu
program: 1.892 rumah tangga atau 43,8% menerima dua program atau lebih."

Uji: apakah kalimat pertama memuat angka, nama, atau fakta yang tidak ada di judul? Bila ya,
pertahankan. Bila tidak, hapus kalimat itu dan mulai dari isi.

Bentuk ini muncul secara alami karena judul wajib berupa temuan dan kalimat pertama wajib memuat
klaim. Keduanya bertemu di titik yang sama. Yang membedakan pengulangan dari penegasan adalah apakah
bukti ikut hadir.

## Pola normatif: penilaian yang tidak berdiri sendiri

Tiga pola berikut mengatur satu persoalan yang sama: **penilaian yang tidak menyebut kriterianya.**

Dasarnya bukan larangan menilai. Naskah pengawasan justru wajib menilai, dan penilaian yang sah adalah
penilaian terhadap kriteria yang disebut. Yang dilarang adalah penilaian yang tidak menyebut apa yang
dijadikan tolok ukur, karena pembaca tidak dapat memeriksanya.

Bedakan tiga hal:

| Jenis | Isi | Boleh di badan argumen? |
|---|---|---|
| Deskriptif | keadaan yang didukung bukti | ya, selalu |
| Evaluatif | penyimpangan dari kriteria yang disebut | ya, justru wajib |
| Normatif | keharusan atau penilaian tanpa kriteria | tidak |

**26. Penilaian tanpa kriteria.** Kalimat yang menyatakan sesuatu kurang, lemah, belum memadai, atau
perlu diperbaiki, tanpa menyebut pembanding atau tolok ukurnya.

> Tanpa kriteria: Pengendalian internal atas pengadaan masih lemah.
>
> Dengan kriteria: Prosedur pengadaan menetapkan persetujuan berjenjang sebelum kontrak, dan 3 dari
> 12 kontrak sampel ditandatangani tanpa persetujuan itu.

Bentuk tanpa kriteria mengundang perdebatan, karena pembaca dapat menjawab bahwa menurut ukurannya
sendiri keadaan itu sudah cukup. Bentuk dengan kriteria tidak dapat dibantah dengan cara yang sama.

Uji: **sebutkan tolok ukurnya.** Bila tidak dapat disebut, ganti penilaian itu dengan keadaan yang
dapat diperiksa.

**Dua tempat yang dikecualikan.**

Judul benang dan kalimat topik pada Ringkasan Eksekutif memang berupa penilaian, dan itu disengaja.
Judul benang wajib menyatakan temuan, dan Ringkasan Eksekutif wajib menyatakan aspek yang dibahas
sebelum buktinya. Keduanya dikecualikan dari pola ini.

Yang diperiksa adalah **badan benang**: kalimat-kalimat yang menyampaikan bukti dan penalaran. Di sana
penilaian harus disertai kriteria, atau diganti dengan keadaan yang dapat diperiksa.

Batas ini penting karena tanpa-nya setiap judul benang akan melanggar aturannya sendiri, dan aturan
yang melanggar dirinya sendiri akan diabaikan seluruhnya.

**27. Kata pembatas yang menyelipkan penilaian.** "Baru", "hanya", "masih", "belum", "semata",
"sekadar" pada pernyataan faktual.

Kata-kata ini menyatakan bahwa keadaan seharusnya berbeda, tanpa menyebut atas dasar apa. Panduan
penulisan laporan audit menyebut bentuk Inggrisnya, kata "only", sebagai penilaian tersirat tentang
tingkat keseriusan, dan menyarankan menghapusnya.

**Pembedaan yang menentukan: kata pembatas sebelum angka, dan sebelum kata kerja atau cakupan.**

Sebelum angka, kata pembatas menyatakan bahwa jumlahnya terlalu kecil atau terlalu besar. Itu penilaian,
dan tanpa kriteria ia tidak dapat diperiksa.

> Menyelipkan penilaian: Hingga akhir 2025 baru 412 dari 1.284 sarana berstatus aset desa.
>
> Faktual: Hingga akhir 2025 sebanyak 412 dari 1.284 sarana berstatus aset desa, sedangkan 872 sarana
> tercatat sebagai aset kabupaten.

Sebelum kata kerja atau cakupan, kata pembatas menyatakan batas, bukan penilaian, dan itu sah.

> Sah: pengujian hanya mencakup parameter mikrobiologi, verifikasi hanya dapat dilakukan atas rumah
> tangga yang menyanggah, usulan hanya disusun dari hasil musyawarah desa, dan kabupaten hanya menguji
> pada saat serah terima.

Keempatnya menjawab "sebatas apa", bukan "apakah cukup". Pembaca dapat memeriksanya tanpa perlu
tolok ukur, karena batasnya dinyatakan.

**Pembedaan pada "belum".**

Yang dilarang hanya bentuk yang diikuti penilaian mutu:

> Dilarang: belum optimal, belum memadai, belum efektif, belum sepenuhnya tercapai, belum berjalan
> sebagaimana mestinya, belum tertangani dengan baik.

Yang dibiarkan adalah bentuk yang diikuti keadaan atau kemampuan yang dapat diperiksa:

> Dibiarkan: belum memiliki peraturan desa tentang tarif, belum menyampaikan laporan biaya, belum
> memiliki petugas tetap, belum dapat disimpulkan, belum dapat dipertanggungjawabkan, belum cukup untuk
> menyimpulkan hubungan sebab-akibat.

Bentuk kedua menyatakan keadaan atau batas kemampuan, dan pembaca dapat membuktikan atau membantahnya
sendiri. Perbedaan ini yang menentukan, bukan kata "belum" itu sendiri.

**28. Keharusan di badan argumen.** "Perlu", "harus", "seharusnya", "semestinya", "hendaknya",
"diharapkan", "perlunya", "sudah saatnya".

Di bagian rekomendasi, kata-kata ini wajar dan diperlukan. Di badan argumen, ia menandakan bahwa
simpulan belum ditulis: penulis berhenti pada keharusan karena belum merumuskan akibat.

> Keharusan: Fungsi dan mutu perlu dilaporkan sebagai dua ukuran terpisah.
>
> Akibat: Selama keduanya dilaporkan sebagai satu status, sarana yang mengalirkan air tidak layak
> tetap terhitung sebagai capaian.

Bentuk kedua menyatakan apa yang timbul dari keadaan, dan itu yang menjadi dasar rekomendasi. Bentuk
pertama melompat langsung ke tindakan, sehingga pembaca tidak tahu mengapa tindakan itu diperlukan.

**Pembedaan pada "harus" dan "seharusnya" dalam penalaran.**

Kata yang sama dapat menyatakan keharusan tindakan atau keniscayaan logis. Yang kedua sah, dan justru
merupakan bentuk reasoning yang baik.

> Keniscayaan logis, sah: Dua ukuran yang mengukur hal yang sama seharusnya bergerak searah, sedangkan keduanya
> di sini bergerak berlawanan, sehingga keduanya mengukur hal berbeda.
>
> Keniscayaan logis, sah: Karena penjelasan yang bersifat lokal tidak dapat menerangkan pola yang
> seragam, faktor penentunya harus berlaku pada semua sarana.

**Uji yang dipakai: dapatkah kalimat itu dipindahkan apa adanya ke bagian rekomendasi?**

Bila ya, ia keharusan tindakan yang salah tempat. Bila tidak, ia keniscayaan logis yang sah. Uji ini
sama dengan uji pada kaitan ke depan di [mesin benang](mesin-benang.md).

Batasnya pada **bagian rekomendasi**, bukan pada berkasnya. Kata preskriptif pada butir rekomendasi
tidak dihitung sebagai pelanggaran.

## Pola rujukan dan arah: yang samar harus dinyatakan

Pola-pola berikut mengatur satu persoalan: **pembaca harus dapat menyebut apa yang dibahas, siapa yang
membahasnya, dan apa yang menyebabkan apa, tanpa membuka kalimat, paragraf, atau berkas lain.** Pada
naskah pengawasan, pembaca berpindah bagian, memasuki naskah dari tengah, dan di antara dua paragraf
sering terselip tabel. Kata tunjuk yang menggantikan objek atau argumen, dan sebab-akibat yang
diselipkan sebagai keterangan, memutus alur itu meskipun membuat kalimat lebih pendek.

Pola 29 dan 30 berbeda dari pola 22. Pola 22 melarang kewenangan yang dipinjam sebagai pengganti isi.
Pola 29 dan 30 mewajibkan pihak dan objek yang sudah diketahui namanya tetap disebut namanya. Pola 31
mewajibkan arah hubungan sebab-akibat dinyatakan, bukan diserahkan kepada tafsir pembaca. Pola 32
melarang verba atribusi yang menggeser pelaku penilaian dari penilai kepada entitas objek. Pola 33
melarang dokumen bahan disebut sebagai sumber, pola 34 melarang titik dua dan titik koma menjadi
perekat argumen, dan pola 37 melarang rujukan pendek ke argumen yang menuntut pembaca mengingat
kalimat sebelumnya.

**29. Rujukan tidak langsung yang memutus konteks.** Paragraf dibuka dengan kata tunjuk yang
menggantikan objek yang baru disebut pada paragraf sebelumnya: "Ketiadaan itu", "Hal tersebut",
"Penyebabnya terletak pada", "Kedua kelompok", "Dana itu", "Angka itu", "Kejadian serupa",
"Terdapat satu perbaikan".

> Memutus: ... tidak satu pun menyebut pengendalian kecurangan.
> Ketiadaan itu tidak berasal dari batas kosakata dokumen.
>
> Bersambung: ... tidak satu pun menyebut pengendalian kecurangan.
> Pengendalian kecurangan tidak tercantum dalam prosedur itu bukan karena kosakata dokumennya
> terbatas.

Uji: **tutup paragraf sebelumnya, lalu baca paragraf ini.** Bila pembaca tidak dapat menyebut apa yang
dibahas, rujukan itu memutus konteks. Uji kedua: kalimat itu harus dapat dipindahkan ke bagian lain
tanpa kehilangan makna. Bila tidak dapat, ia bergantung pada konteks dan harus diperbaiki.

Yang tetap sah: kata tunjuk yang objeknya berada pada kalimat yang sama dan namanya disebut ("prosedur
itu tidak memuat ..."). Penghubung "karena itu" dibahas pada pola 31. Pola ini mengatur pembukaan
paragraf; rujukan yang sama di dalam paragraf, antar kalimat, diatur pola 37.

**30. Sebutan umum yang menggantikan nama pihak, unit, atau dokumen.** "Perusahaan", "BUMN",
"asesor", "unit pengawasan", "pihak yang berwenang", "laporan tersebut", "dokumen itu", "berbagai
pihak".

Naskah pengawasan menyebut pihak yang akan dimintai pertanggungjawaban. Sebutan umum memindahkan
pertanyaan "siapa" kepada pembaca, dan pada naskah sintesa pertanyaan itu tidak dapat dijawab dari
naskahnya sendiri.

> Umum: Menurut hasil penilaian asesor, peran itu belum tercantum.
>
> Bernama: Menurut rekomendasi lembaga penilai tata kelola, peran peninjauan struktur modal dan utang
> belum tercantum dalam pedoman dewan komisaris perusahaan itu.

Aturan penamaan:

- **Pihak.** Nama badan hukum pada penyebutan pertama beserta singkatannya, lalu singkatan itu. Contoh
  bentuknya: nama lengkap badan hukum diikuti singkatan dalam tanda kurung, dan sesudah itu cukup
  singkatannya.
- **Unit.** Nama unit apa adanya, sesuai dokumen objek: nama divisi, nama departemen, atau nama satuan
  kerja sebagaimana tertulis pada dokumen yang diperiksa.
- **Dokumen.** Dokumen objek yang dinilai (misalnya Pedoman Manajemen Risiko, RKAP, laporan tahunan)
  dan dokumen rujukan kriteria atau argumen (peraturan, standar, kajian) ditulis namanya beserta
  penerbitnya: nomor dokumen, judul, revisi, dan unit yang menerbitkannya. Dokumen bahan naskah
  tidak disebut; aturannya pada pola 33.
- **Jabatan.** Jabatan yang benar-benar ada pada dokumen objek, bukan jabatan yang wajar menurut
  struktur umum. Jabatan yang dikarang membuat rekomendasi tidak dapat disampaikan.

Pengecualian: nama resmi yang memang memuat kata umum (nama dokumen resmi yang berakhir dengan kata
"Perusahaan", misalnya), istilah teknis, dan kutipan peraturan.

Batas pola ini: penamaan tidak boleh menambah fakta. Bila nama pihak tidak ada di bahan, tulis
"pihak yang tidak disebut dalam bahan", jangan diisi dengan nama yang paling mungkin.

**31. Sebab-akibat yang diselipkan sebagai keterangan.** "Karena itu" dipakai sebagai sisipan di
tengah kalimat, sehingga arah sebab-akibatnya tidak terbaca. Frasa ini ambigu dalam bahasa Indonesia:
ia dapat berarti "oleh sebab itu" (maju, menerangkan akibat) dan dapat berarti "karena hal itu"
(mundur, menerangkan sebab). Pembaca tidak dapat memastikan yang mana, dan penulisnya sendiri sering
tidak memutuskan.

> Maju: Akuntabilitas kinerja keuangan pada periode ini karena itu tidak terwujud.
>
> Mundur: Skor yang naik karena itu mengukur kelengkapan dokumen.

Kedua kalimat memakai frasa yang sama untuk arah yang berlawanan. Yang pertama menyimpulkan akibat,
yang kedua menerangkan sebab, dan tidak ada penanda yang membedakannya selain tafsir pembaca.

Perlakuan: **tulis arahnya secara eksplisit**, dan pilih bentuk yang sesuai sifat kalimatnya.

| Sifat kalimat | Bentuk yang dipakai |
|---|---|
| Menerangkan akibat | "Hal ini menyebabkan ...", "Seluruh keadaan di atas menyebabkan ..." |
| Menerangkan sebab | "... disebabkan oleh ...", "Hal ini disebabkan oleh ..." |
| Menyimpulkan, bukan menyebabkan | "Hal ini menunjukkan bahwa ...", "... berarti ..." |

Ketiga baris itu berbeda dan tidak boleh diseragamkan. Kalimat yang menyimpulkan tidak boleh memakai
"menyebabkan", karena menyimpulkan bukan menyebabkan.

"Hal ini" pada tiap baris hanya sah bila menunjuk satu keadaan yang disebut namanya pada kalimat
sebelumnya. Bila yang dirujuk rangkaian argumen atau beberapa kalimat, sebut keadaannya (pola 37).

> Salah bentuk: Hal ini menyebabkan penurunan kinerja telah terdeteksi tetapi tidak ditindaklanjuti.
> (mendeteksi bukan akibat)
>
> Benar bentuk: Ketiga keadaan itu menunjukkan bahwa penurunan kinerja telah terdeteksi tetapi tidak
ditindaklanjuti.

**"Disebabkan oleh", bukan "disebabkan karena".** Keduanya sama-sama menandai sebab, sehingga
pemakaian bersama adalah pemborosan. Bentuk baku menurut kaidah adalah "disebabkan oleh".

**Kapan "karena itu" masih boleh.** Hanya bila arah sebab-akibatnya sudah jelas dari kalimat
sebelumnya, sehingga pembaca tidak perlu memilih tafsir. Bila kalimat sebelumnya dipisahkan tabel,
atau bila kalimat sebelumnya memuat lebih dari satu keadaan, arahnya tidak lagi jelas dan bentuk
eksplisit wajib dipakai.

> Boleh: Liabilitas turun 6,07%. Karena itu rasionya membaik. (arah tunggal dan jelas)
>
> Tidak boleh: ... tabel ... Kecukupan modal kerja karena itu bersifat nominal. (kalimat sebelumnya
> berupa tabel, arahnya tidak terbaca)

Uji: **hapus "karena itu", lalu tanya apakah pembaca masih tahu apa yang menyebabkan apa.** Bila
tidak, ganti dengan bentuk eksplisit pada tabel di atas.

Batas pola ini: penggantian menambah kata, dan itu disengaja. Satu kalimat yang menyebut sebab dan
akibatnya secara terpisah lebih panjang daripada satu kalimat yang menyelipkan keduanya, dan
panjangnya itu yang membuat arahnya terbaca.

**Klausa "ketika" tidak menyatakan arah sebab-akibat.** "Ketika Lini Kedua tidak menyerahkan risiko
utama, kesenjangan peran tidak terdeteksi" menyatakan dua keadaan berdampingan tanpa menyebut mana
yang menyebabkan mana. Tulis arahnya dengan "hal ini menyebabkan", "akibatnya", atau "sehingga":
"Lini Kedua tidak menyerahkan risiko utama, hal ini menyebabkan kesenjangan peran tidak terdeteksi".
"Hal ini" di sini sah karena menunjuk satu keadaan yang disebut namanya pada kalimat yang sama.

**Istilah bahan untuk tindak lanjut.** Bila bahan memakai "ditindaklanjuti" untuk rekomendasi yang
belum diselesaikan, pakai istilah itu, bukan "dijalankan": "rekomendasi perbaikan belum
ditindaklanjuti manajemen". Satu istilah untuk satu hal sepanjang naskah (pola 49).

**32. Verba atribusi yang menggeser pelaku penilaian.** "Mencatat" dan "mencatatkan" dipakai untuk
mengatribusikan angka dan Fase temuan kepada entitas objek, seolah entitas itu yang mencatat
penilaiannya sendiri. Pada naskah pengawasan, penilai adalah BPKP, sedangkan
entitas objek hanya dinilai. Verba itu juga tidak lazim dalam penulisan laporan resmi: bahan sumber
memakai "memuat", "menunjukkan", "melaporkan", dan "tercatat", bukan "mencatat".

> Bergeser: PAM Jaya mencatat parameter eskalasi pada Fase 1.
>
> Langsung: Parameter eskalasi PAM Jaya berada pada Fase 1.
>
> Bergeser: JAKPRO mencatat 15 pegawai bersertifikat.
>
> Langsung: JAKPRO memiliki 15 pegawai bersertifikat.

Perlakuan: **tulis keadaan entitas secara langsung**, tanpa verba atribusi yang menggeser pelaku.
Pelaku yang benar-benar melakukan sesuatu tetap boleh disebut: "JIEP mengirim peringatan dini ke surel
Risk Officer" adalah tindakan entitas, bukan atribusi penilaian. Bila asal angka perlu disebut, sebut
jenis penilaian dan tahun buku yang dinilai, bukan nama atau nomor dokumen bahan (pola 33), atau
gunakan "menunjukkan" dengan subjek angkanya.

Uji: **hapus verba atribusinya, lalu tanya apakah kalimat masih menyatakan fakta yang sama.** Bila ya,
verba itu tidak menambah isi dan penggeseran pelakunya harus dibuang.

Batas pola ini: "mencatat" sebagai tindakan nyata entitas (mencatat transaksi, mencatat aset) tetap
sah. Yang dilarang adalah pemakaiannya sebagai pengganti pernyataan langsung tentang hasil penilaian.

**33. Penyebutan dokumen bahan sebagai sumber.** "Berdasarkan LHP Nomor ...", "menurut kertas kerja
...", "Notisi ... menyatakan", "Laporan Hasil Evaluasi ... menunjukkan", atau "sebagaimana tertuang
dalam matriks temuan ...". LHP, notisi, kertas kerja, matriks temuan, ringkasan internal, dan bahan
paparan dari penugasan yang sama adalah dasar bukti, bukan rujukan. Nama, nomor, judul, tanggal, dan
nama berkasnya tidak ditulis di naskah, termasuk di Ringkasan Eksekutif, catatan batas, dan
rekomendasi. Penelusuran ke dokumen bahan cukup ada pada berkas kerja penyusun.

> Menyebut bahan: Menurut LHP-292, kuantitas fungsi risiko Dharma Jaya tidak memadai.
>
> Langsung: Kuantitas fungsi risiko Dharma Jaya tidak memadai.
>
> Menyebut bahan: Berdasarkan Notisi PAM Jaya, pelaporan belum menyertakan indikator peringatan dini.
>
> Langsung: Pelaporan manajemen risiko PAM Jaya belum menyertakan indikator peringatan dini.

Yang boleh disebut adalah dokumen yang berfungsi sebagai **rujukan kriteria** (peraturan, standar,
pedoman penilaian) atau **rujukan argumen** (kajian, literatur), dan **dokumen objek** yang dinilai
(misalnya Pedoman Manajemen Risiko, RKAP, laporan tahunan entitas, keputusan direksi). Istilah metode
atau instrumen, misalnya Risk Maturity Index, boleh disebut karena menerangkan alat ukur, bukan
dokumen sumber. Bila asal penilaian perlu dinyatakan, sebut jenis penilaian dan tahun bukunya
("penilaian tingkat maturitas tahun buku 2025"), bukan judul atau nomornya.

Uji: **hapus nama atau nomor dokumen lalu tanya apakah kalimat masih menyatakan fakta yang sama.**
Bila ya, nama itu tidak menambah isi dan harus dibuang beserta verba atribusinya.

Batas pola ini: nama lembaga penilai (misalnya BPKP Perwakilan Provinsi DKI Jakarta) tetap boleh
disebut bila memang perlu menyatakan siapa yang menilai. Yang dilarang adalah nama, nomor, judul, dan
nama berkas dokumen yang menjadi bahan naskah.

**34. Titik dua dan titik koma sebagai perekat argumen.** "Kapasitas risiko belum ditetapkan pada
kelima BUMD: parameter kapasitas risiko berada pada Fase 1 di tiga BUMD." "Tidak satu pun dari
kelima BUMD menetapkan kriteria dan ambang batas eskalasi risiko; parameter eskalasi berada pada
Fase 1 di dua BUMD." Titik dua dan titik koma sah menurut kaidah, tetapi di badan argumen keduanya
merapatkan klaim, bukti, dan akibat ke dalam satu kalimat. Hubungan antarklausa dinyatakan dengan
kata penghubung atau anak kalimat, atau dipecah menjadi dua kalimat.

Titik dua hanya dipakai untuk (a) mengantar pemerincian yang benar-benar berupa daftar, (b) menutup
label atau kolom, dan (c) mengantar kutipan langsung. Titik koma hanya dipakai untuk daftar bertingkat
yang butirnya sudah memuat koma. Di badan argumen, jumlah titik koma nol.

> Perekat: Kapasitas risiko belum ditetapkan pada kelima BUMD: parameter kapasitas risiko berada
> pada Fase 1 di tiga BUMD dan Fase 2 di dua BUMD.
>
> Mengalir: Kapasitas risiko belum ditetapkan pada kelima BUMD karena parameter kapasitas risiko
> berada pada Fase 1 di tiga BUMD dan Fase 2 di dua BUMD.

> Perekat: Tidak satu pun dari kelima BUMD menetapkan kriteria dan ambang batas eskalasi risiko dari
> Direksi kepada Dewan Komisaris atau Dewan Pengawas; parameter eskalasi permasalahan kepada Dewan
> Komisaris/Dewan Pengawas berada pada Fase 1 di dua BUMD dan Fase 2 di tiga BUMD.
>
> Mengalir: Tidak satu pun dari kelima BUMD menetapkan kriteria dan ambang batas eskalasi risiko
> dari Direksi kepada Dewan Komisaris atau Dewan Pengawas. Parameter eskalasi permasalahan kepada
> Dewan Komisaris atau Dewan Pengawas berada pada Fase 1 di dua BUMD dan Fase 2 di tiga BUMD.

> Pemerincian yang sah: Penilaian mencakup lima aspek dimensi: Budaya dan Kapabilitas Risiko,
> Organisasi dan Tata Kelola Risiko, Kerangka Risiko dan Kepatuhan, Proses dan Kontrol Risiko, serta
> Model, Data, dan Teknologi Risiko.

Uji: ganti tanda baca itu dengan kata sambung yang sesuai ("karena", "sehingga", "sedangkan",
"tetapi") atau titik. Bila kalimat tetap utuh dan maknanya sama, tanda baca itu perekat dan harus
dibuang.

Batas pola ini: daftar resmi bernomor, tabel, kolom formulir, dan kepala nota tetap memakai titik dua
serta titik koma menurut kaidahnya. Yang dibatasi adalah prosa badan argumen, termasuk Ringkasan
Eksekutif.

**37. Rujukan pendek ke argumen yang menuntut pembaca mengingat konteks.** "Itu", "hal itu", "hal
tersebut", "penyebabnya", "akibatnya", "selisihnya", "keduanya", dan "ketiganya" dipakai untuk
menggantikan argumen, rangkaian sebab-akibat, atau hasil perbandingan yang dinyatakan pada kalimat
sebelumnya: "Kedua ukuran bergerak berlawanan, dan itu tidak mungkin terjadi ...", "Penyebabnya dapat
dipisahkan dari pagu", "Keduanya keadaan yang berlaku umum".

Pembaca manusia tidak menyimpan kalimat sebelumnya di penyangga seperti mesin. Ia membaca berpindah
bagian, melewati tabel, membuka naskah di tengah, berhenti lalu kembali. Rujukan yang hanya berupa
"itu" memindahkan satu langkah penafsiran kepada pembaca, dan langkah itu tidak selalu berhasil. Yang
hilang bukan kata, melainkan konteks.

> Terlalu pendek: Ketiadaan kewajiban pemeliharaan membuat sarana rusak setelah serah terima. Itu
> tidak tercatat dalam laporan aset desa.
>
> Menyebut ulang: Ketiadaan kewajiban pemeliharaan membuat sarana rusak setelah serah terima.
> Kerusakan sarana tanpa kewajiban pemeliharaan tidak tercatat dalam laporan aset desa.

> Terlalu pendek: Cakupan di kabupaten itu 94,2% dan fungsionalitasnya 41,2%. Keduanya bergerak
> berlawanan.
>
> Menyebut ulang: Cakupan di kabupaten itu 94,2% dan fungsionalitasnya 41,2%. Cakupan dan
> fungsionalitas bergerak berlawanan.

Perlakuan:

- **Kata tunjuk yang berdiri sendiri** — "itu", "hal ini", "hal itu", "hal tersebut", "keadaan itu",
  "keduanya", "ketiganya", "penyebabnya", "akibatnya", "selisihnya" — tidak dipakai untuk menggantikan
  argumen, rangkaian sebab-akibat, atau hasil perbandingan, meskipun antesedennya berada pada kalimat
  yang baru saja dibaca. Ganti dengan frasa yang menyebut isinya, atau ulangi objek dan angkanya.
- **"X itu" dan "X tersebut"** tetap sah bila X adalah nama objek yang spesifik ("definisi akses itu",
  "Selisih 16,2 poin tersebut") dan objeknya disebut pada kalimat yang sama. Bila objeknya baru
  disebut lebih dari satu kalimat sebelum kalimat itu, atau ada kandidat lain di antaranya, sebut ulang
  namanya.
- **Sebab dan akibat** mengikuti pola 31 dan aturan ini sekaligus: "Hal ini menyebabkan ..." hanya sah
  bila "hal ini" menunjuk satu keadaan bernama pada kalimat sebelumnya; bila yang dirujuk rangkaian
  argumen, sebut keadaannya. "Hal ini ditunjukkan oleh ..." sah dengan syarat yang sama, karena
  penyebut bukti itu diatur pola 46.

Pengulangan objek, angka, atau inti argumen yang menggantikan kata tunjuk **bukan kemubaziran**. Yang
diukur sebagai kemubaziran adalah daftar tertutup pada [prosa](prosa.md), dan daftar itu tidak memuat
pengulangan yang memulihkan konteks. Batasnya pada bagian "Kejelasan rujukan mendahului keringkasan"
di berkas yang sama.

Uji: **tutup semua kalimat sebelumnya, lalu baca kalimat ini sendiri.** Bila pembaca tidak dapat
menyebut apa yang dibahas, rujukannya terlalu pendek. Uji ini berbeda dari uji pola 29: pola 29 menguji
pembukaan paragraf, pola 37 menguji setiap kalimat, karena pembaca dapat berhenti di tengah paragraf.

Batas pola ini: "karena itu" yang arahnya jelas tetap diatur pola 31. Kata tunjuk "itu" sebagai
pengganti "tersebut" diatur pola 39.

## Pola diksi dan keformalan

**38. Diksi kiasan yang menggantikan hubungan formal.** Kata seperti "berpijak", "berpijakan",
"bertumpu", "melekat", "menjangkau", "diserap", "bergerak", "melahirkan", "menelan", "mengakar",
"membumi", "mencerminkan", "menjadi jangkar", "pilar", "tonggak", dan "berhenti pada" (seperti
"kebijakan berhenti pada pernyataan") dipakai sebagai kiasan untuk hubungan yang dapat dinyatakan
lugas.

> Kiasan: Pengawasan risiko belum berpijak pada kriteria yang dapat diuji.
>
> Lugas: Pengawasan risiko belum didasarkan pada kriteria yang dapat diuji.

> Kiasan: Sanksi belum diserap ke dalam kebijakan.
>
> Lugas: Sanksi belum dikaitkan dengan kebijakan.

Perlakuan: ganti dengan hubungan lugas yang sesuai. "Berpijak pada" menjadi "berdasarkan" atau
"didasarkan pada"; "diserap ke dalam" menjadi "dikaitkan dengan" atau "dimasukkan ke dalam";
"menjangkau" menjadi "mencakup"; "melekat pada" menjadi "menjadi bagian dari"; "bertumpu pada"
menjadi "berdasarkan"; "bergerak" menjadi "berubah" atau "berkembang"; "berhenti pada" menjadi
"hanya berupa" atau "terbatas pada". Uji: ganti dengan hubungan
lugas, lalu tanya apakah maknanya berubah. Bila tidak, kiasan itu hiasan dan dibuang.

**39. "Itu" sebagai kata tunjuk pengganti "tersebut".** Kata tunjuk "itu" dipakai berulang
sebagai padanan "tersebut": "ambang itu", "susunan itu", "peran itu", "ketidaksesuaian itu".
Dalam naskah kedinasan, kata tunjuk yang mengikat kalimat ke objek yang sudah disebut memakai
"tersebut", bukan "itu".

> Kurang formal: Ambang itu membuat Dewan tidak memiliki pemicu.
>
> Formal: Ambang tersebut membuat Dewan tidak memiliki pemicu.

Perlakuan: ganti "itu" dengan "tersebut" bila kata tunjuknya mengikat objek yang namanya disebut pada
kalimat itu atau kalimat sebelumnya. Bila objeknya lebih dari satu kalimat sebelumnya, atau yang dirujuk
adalah argumen, sebut ulang nama objeknya (pola 37). Jangan menukar semua "itu" menjadi "tersebut"
secara mekanis: "tersebut" berulang pada satu paragraf kembali terbaca kaku, dan pada titik itu ulangi
nama objeknya. "Itu" dalam "karena itu" yang arahnya jelas tetap diatur pola 31.

**40. Pemadatan dengan menghilangkan kata tugas.** Kata tugas seperti "dengan", "oleh", "pada",
"kepada", "bagi", "dalam", "terhadap", "untuk", dan "serta" dihilangkan agar kalimat lebih pendek,
sehingga dua frasa bertumpuk tanpa hubungan yang dinyatakan.

> Terpangkas: Kuantifikasi risiko belum didukung basis data kejadian dan kerugian.
>
> Utuh: Kuantifikasi risiko belum didukung oleh basis data kejadian dan kerugian.

> Terpangkas: Laporan disampaikan Direksi dan Dewan Komisaris.
>
> Utuh: Laporan disampaikan kepada Direksi dan Dewan Komisaris.

Perlakuan: pasangkan kembali kata tugas yang dituntut verba atau hubungan antarfrasa. Bentuk yang
paling sering terpangkas: "didukung" dan "diikuti" tanpa "oleh"; "terdiri" tanpa "atas"; "mengacu"
serta "merujuk" tanpa "pada"; "menyampaikan" tanpa "kepada"; "tergabung" tanpa "dalam". Ringkas
bukan berarti memotong kata tugas; kata tugas yang memindahkan hubungan ke pembaca justru mubazir
dihilangkan.

**41. Pelaku pasif di belakang kalimat sebagai keterangan tempat.** Nama pihak diletakkan di ujung
kalimat sebagai keterangan "di [nama]", sedangkan kalimatnya berbentuk pasif: "Batas kuantitatif
selera risiko belum disajikan terpisah di JIEP". Bentuk itu sah menurut kaidah, tetapi menempatkan
pelaku di belakang dan tidak lazim pada struktur kalimat kedinasan.

> Tidak lazim: Batas kuantitatif selera risiko belum disajikan terpisah di JIEP.
>
> Lazim: JIEP belum menyajikan batas kuantitatif selera risiko secara terpisah.

Perlakuan: jadikan nama pihak subjek kalimat aktif. Bila pelakunya memang tidak perlu disebut, hapus
keterangan pelakunya dan sisakan pasif resmi yang sah (kedinasan K4): "Batas kuantitatif selera risiko
belum disajikan secara terpisah". "Di [nama pihak]" tidak dipakai sebagai cara menyebut pelaku;
untuk pihak dipakai "pada" (pola 44).

**42. Deret kasus tanpa penyambung pembanding.** Dua kasus atau lebih ditulis berturut-turut dengan
pola yang sama dan tanpa penyambung: "Pada JIEP, hal ini terjadi. Pada PAM Jaya, hal ini terjadi."
Deret seperti itu terdengar kaku dan menyamakan kasus yang mungkin berbeda.

> Kaku: Pada JIEP, sistem belum terintegrasi. Pada PAM Jaya, sistem belum terintegrasi.
>
> Bersambung: Pada JIEP, sistem belum terintegrasi. Sedangkan pada PAM Jaya, sistem belum
tersambung dengan data unit bisnis.

Perlakuan: kalimat kedua dan seterusnya dibuka penyambung pembanding yang menyatakan hubungan
sesungguhnya: "sedangkan", "sementara itu", "berbeda dengan", "sebaliknya", "di sisi lain". Pilih
penyambung yang sesuai dengan hubungannya; "adapun" tetap dilarang (pola 36). Bila kasusnya tidak
dibandingkan, satukan ke dalam satu kalimat atau satu pola, misalnya "Pada JIEP dan PAM Jaya, ...".

**43. Penanda contoh yang dihilangkan.** Contoh ditempelkan langsung setelah pernyataan umum tanpa
penanda, sehingga pembaca membacanya sebagai daftar lengkap: "Abstrak dicatat pada beberapa publikasi,
*Working Paper* Bank Indonesia Nomor 4, *Policy Paper* Kementerian Keuangan Tahun 2025."

> Tanpa penanda: Kelemahan tampak pada laporan tahunan, laporan triwulanan, dan berita acara rapat.
>
> Berpenanda: Kelemahan tampak antara lain pada laporan tahunan, laporan triwulanan, dan berita
> acara rapat.

Perlakuan: sebut penandanya, yaitu "misalnya", "contohnya", "antara lain", atau "seperti". Pilih
satu dan pakai konsisten dalam satu benang. Penanda contoh tidak dipakai pada daftar yang memang
lengkap, dan tidak diulang pada setiap rincian; paling banyak satu penanda per benang kecuali daftar
memang terpisah-pisah. "Seperti misalnya" tetap dilarang (pola 36).

**44. "Di" untuk pihak atau objek.** Preposisi "di" dipakai untuk pihak, objek, dokumen, atau
bagian, misalnya "di JIEP", "di perusahaan", "di pedoman", sedangkan "di" semestinya untuk tempat
fisik.

> Salah: Pemutakhiran daftar risiko di aplikasi PARIS baru mencapai 25%.
>
> Benar: Pemutakhiran daftar risiko pada aplikasi PARIS baru mencapai 25%.

Perlakuan: pakai "pada" untuk pihak, objek, dokumen, waktu, bagian, parameter, dan instrumen:
"pada JIEP", "pada PAM Jaya", "pada Pedoman Manajemen Risiko", "pada tahun 2025", "pada lini pertama".
"Di" tetap dipakai untuk tempat fisik dan wilayah: "di Jakarta", "di kawasan industri", "di kantor pusat".

**45. Istilah asing tanpa pemiringan.** Kata atau frasa bahasa asing yang dipakai eksplisit ditulis
miring: *stress test*, *roadmap*, *loss event database*, *risk register*, *risk appetite*, *dashboard*,
*good practice*, *self-assessment*. Nama lembaga, nama resmi dokumen, nama jabatan, dan singkatan resmi
tidak dimiringkan: Badan Pengawasan Keuangan dan Pembangunan, PT Jakarta Propertindo (Perseroda),
JIEP, RKAP. Penulisan miring ini berlaku pada setiap kemunculan, bukan hanya pada kemunculan pertama.

**46. Bukti disajikan sebagai sebab.** Kata "karena" dipakai untuk menyambung klausa yang
sesungguhnya berisi bukti atau tempat keadaan itu terlihat, bukan sebab yang menghasilkan keadaan
tersebut.

> Keliru: Penentuan prioritas belum konsisten dengan selera risiko karena pada Perumda Dharma Jaya
> masih terdapat kesalahan klasifikasi tingkat prioritas akibat desain matriks risiko.
>
> Benar: Penentuan prioritas belum konsisten dengan selera risiko, yang tampak pada kesalahan
> klasifikasi tingkat prioritas pada Perumda Dharma Jaya akibat desain matriks risiko.

Perlakuan: bedakan sebab dari bukti. Bila klausa sesudahnya menunjukkan tempat atau tanda yang
membuktikan klaim, pakai "terlihat pada", "tercermin pada", "tampak pada", atau "ditunjukkan oleh".
"Karena" hanya dipakai bila klausa sesudahnya benar-benar menghasilkan klausa sebelumnya. Uji: bila
klausa sesudahnya dihapus, apakah keadaan sebelumnya tetap terjadi? Bila tidak, itu sebab; bila ya,
itu bukti. Perhatikan bahwa "tampak", bukan "nampak", adalah bentuk baku.

**47. Akibat yang belum diuji ditulis sebagai fakta.** Keadaan yang belum dapat disimpulkan ditulis
seolah sudah pasti, misalnya "keyakinan belum diberikan" untuk penilaian yang belum dilakukan.

> Berlebih: Satuan pengawas internal belum melakukan evaluasi, sehingga keyakinan yang memadai belum
> diberikan.
>
> Tepat: Satuan pengawas internal belum melakukan evaluasi, sehingga keyakinan yang memadai belum
> dapat dipastikan.

Perlakuan: bedakan pernyataan tentang yang belum terjadi dari pernyataan tentang yang belum dapat
disimpulkan. Bila yang belum ada adalah pengujian atau penilaian, tulis "belum dapat dipastikan",
"belum dapat dinilai", atau "belum dapat disimpulkan".

**48. Personifikasi subjek abstrak.** Subjek abstrak diberi tindakan atau kepemilikan yang hanya
melekat pada pelaku manusia atau lembaga: "tindak lanjut rekomendasi tidak memiliki pihak yang
memantau".

> Personifikasi: Tanpa lini ketiga yang independen, tindak lanjut rekomendasi tidak memiliki pihak
> yang memantau secara sistematis.
>
> Langsung: Tanpa lini ketiga yang independen, tidak ada pemantauan atas tindak lanjut rekomendasi
> secara sistematis.

Perlakuan: ubah menjadi "tidak ada + nomina tindakan" atau sebut pelakunya. "Kebijakan memiliki
sasaran" menjadi "kebijakan menetapkan sasaran" atau "sasaran ditetapkan dalam kebijakan".

**49. Istilah baku yang dipendekkan.** Istilah baku pada bahan atau pada peraturan dipendekkan di
sebagian kalimat, sehingga satu hal disebut dengan dua nama: "dasar keputusan" di samping "pengambilan
keputusan", "kejadian" di samping "kejadian risiko", "skor" di samping "skor maturitas risiko",
"peran tersebut" di samping "peran lini pertama".

Perlakuan: pakai istilah baku yang utuh pada setiap kemunculan, lalu singkat hanya bila sudah
disebut utuh pada kalimat sebelumnya. Jangan memendekkan istilah hanya agar kalimat lebih pendek.

**50. Tahun atau nomor konkret yang tidak disebut pada penyebutan pertama.** "Tahun penilaian" atau
"periode penilaian" dipakai berulang tanpa pernah disebut tahunnya.

> Kurang: Pada tahun penilaian, kelima BUMD belum memiliki kriteria ...
>
> Lengkap: Pada tahun penilaian yaitu tahun 2025, kelima BUMD belum memiliki kriteria ...

Perlakuan: sebut tahun, nomor, atau satuan konkret pada penyebutan pertama, lalu singkat pada
penyebutan berikutnya. Penyebutan pertama yang membiarkan pembaca menebak tahunnya adalah temuan.

**51. Kalimat topik tanpa aktor dan tanpa bukti di Ringkasan Eksekutif.** Paragraf Ringkasan
Eksekutif dibuka dengan kalimat pendek yang hanya menamai aspek, misalnya "Kerangka risiko belum
operasional." atau "Data dan teknologi risiko belum menghasilkan peringatan dini.", lalu buktinya
menyusul. Pada Ringkasan, aspek yang belum disebut aktornya dan belum membawa angka tidak memberi
pembaca apa pun yang dapat dipegang.

> Tanpa pegang: Kerangka risiko belum operasional. Pada KCI dan PT Railink, kapasitas risiko belum
> menjadi dasar penetapan selera risiko, ...
>
> Langsung: Pada KCI dan PT Railink, kapasitas risiko belum menjadi dasar penetapan selera risiko,
> sedangkan pada KBN selera risiko belum diterapkan secara efektif ...

Perlakuan: hapus kalimat topik itu dan mulai paragraf langsung dari keadaan yang menyebut aktor,
angka, atau nama objeknya. Kalimat topik yang memuat klaim sekaligus nama aktor atau angka tidak
termasuk dan tetap dipakai. Penilaian umum tanpa bukti di badan benang diatur pola 26.

**52. Uraian kewenangan pada pengantar rekomendasi.** Pengantar rekomendasi menjelaskan panjang
kewenangan aktor, misalnya "sesuai kewenangannya untuk menetapkan kebijakan tata kelola BUMN dan
mengawasi penyelenggaraan kebijakan pengelolaan BUMN". Kewenangan yang sudah terbaca dari nama
jabatan dan dari bunyi butirnya tidak perlu diulang.

> Bertele-tele: Berdasarkan uraian tersebut, kami merekomendasikan kepada Kepala Badan Pengaturan
> BUMN, sesuai kewenangannya untuk menetapkan kebijakan tata kelola BUMN dan mengawasi
> penyelenggaraan kebijakan pengelolaan BUMN, agar:
>
> Langsung: Berdasarkan uraian tersebut, kami merekomendasikan kepada Kepala Badan Pengaturan BUMN
> (BP BUMN), agar:

Perlakuan: sebut aktor penerima rekomendasi beserta singkatannya, lalu "agar:". Dasar kewenangan yang
memang diperlukan pembaca cukup diletakkan sekali sebagai anak kalimat pada butir yang memerlukannya,
bukan pada pengantar.

**53. Deiksis "seperti ini" yang menggantikan objek bernama.** "Seperti ini", "seperti tersebut",
dan "hal seperti ini" dipakai menggantikan objek, keadaan, atau struktur yang baru disebut, padahal
namanya ada dan dapat ditulis ulang.

> Samar: Dengan struktur kepemilikan seperti ini, hasil penilaian risiko belum menjadi dasar ...
>
> Jelas: Dengan struktur kepemilikan risiko tersebut, hasil penilaian risiko belum menjadi dasar ...

Perlakuan: ganti dengan objek yang namanya disebut, atau "struktur kepemilikan risiko tersebut".
Aturannya sejalan dengan pola 37: pengulangan nama objek yang memulihkan konteks bukan kemubaziran.

**54. Istilah "ambang batas" dipendekkan menjadi "ambang pemicu".** "Ambang pemicu" dan "ambang
batas" dipakai berganti-ganti untuk hal yang sama, sehingga pembaca mengira ada dua ukuran.

> Tidak konsisten: KRI belum dirancang sebagai sistem peringatan dini dengan ambang pemicu, padahal
> indikator risiko utama menuntut ambang batas yang ditetapkan lebih dahulu.
>
> Konsisten: KRI belum dirancang sebagai sistem peringatan dini dengan ambang batas pemicu, padahal
> indikator risiko utama menuntut ambang batas yang ditetapkan lebih dahulu.

Perlakuan: pilih satu istilah dan pakai pada setiap kemunculan, yaitu "ambang batas" atau "ambang
batas pemicu" bila yang dimaksud nilai pemicu. Ini perluasan pola 49 untuk istilah risiko yang lazim
dipendekkan.

## Yang tidak boleh disentuh

- Angka, satuan, periode, penyebut, cakupan. Jangan dibulatkan atau disederhanakan.
- Nama lembaga, jabatan, singkatan resmi, nomor peraturan. Tulis persis.
- Kutipan dan dasar hukum.
- **Penanda keyakinan dan pernyataan ketidakpastian.** "Indikasi", "belum dapat disimpulkan",
  "perlu diuji", "tidak dievaluasi karena", "berasal dari laporan yang belum diaudit". Semua ini
  adalah isi, bukan lindung nilai yang perlu dipangkas. Penyuntingan bahasa yang menghapusnya
  membuat naskah lebih enak dibaca tetapi menyesatkan, dan itu kerusakan yang lebih berat
  daripada kalimat kaku.
- Kepadatan kalimat pada naskah formal, selama isinya meneruskan argumen.
- **Penyebutan ulang objek atau inti argumen yang memulihkan konteks.** Pengulangan itu bukan
  kemubaziran; ia yang membuat kalimat dapat dibaca sendiri (pola 37).

## Pemeriksaan mekanis

Lima belas hal ini di luar soal gaya, tetapi paling sering lolos dan paling mudah diperiksa.

Pola 29 sampai 45 dan sebagian pola 46 sampai 54 dapat diperiksa dengan mesin memakai
`scripts/uji-pola.py`. Skrip itu menghitung paragraf yang dibuka kata tunjuk, kalimat di dalam paragraf
yang dibuka kata tunjuk dan "itu" yang berdiri sendiri sebagai pengganti klausa sebelumnya (pola 37),
sebutan umum yang menggantikan nama pihak, "karena itu" yang arahnya tidak terbaca, bentuk "disebabkan
karena", verba atribusi "mencatat", rujukan ke dokumen bahan (LHP, notisi, kertas kerja, matriks
temuan, nama berkas), titik koma dan titik dua perekat argumen, kalimat dengan tiga "bahwa" atau lebih,
basa-basi kedinasan dari daftar hitam, deiksis "seperti ini" (pola 53), dan "ambang pemicu" yang
memendekkan "ambang batas pemicu" (pola 54).
Skrip mengeluarkan kode keluar 1 bila ada temuan, sehingga dapat dipakai sebagai penjaga sebelum
naskah diserahkan. Pemeriksaan butir lain tetap dijalankan manual.

1. **Rekonsiliasi angka.** Angka yang muncul lebih dari sekali harus sama, atau selisihnya
   dijelaskan. Periksa juga konsistensi satuan dan jumlah digit.
2. **Tahun.** Periksa setiap tahun pada narasi, tabel, dan sitasi. Salah tahun adalah kesalahan
   yang paling merusak kredibilitas dan paling mudah terjadi saat menyalin.
3. **Salah ketik.** Baca ulang khusus untuk kata terpotong, huruf hilang, dan nama lembaga yang
   salah eja. Naskah yang baik dapat gugur karena satu kata yang salah.
4. **Rujukan tabel, gambar, dan lampiran.** Pastikan setiap nomor yang disebut benar-benar ada
   dan berurutan.
5. **Konsistensi istilah.** Satu program dengan dua nama membuat pembaca mengira ada dua program.
6. **Kata mubazir.** Hitung kemunculan seluruh daftar tertutup pada [prosa](prosa.md). Ambangnya lima
   per 1000 kata. Di atas ambang itu, bersihkan sampai di bawahnya. Ini satu-satunya pemeriksaan yang
   memakai hitungan, dan hitungannya bukan soal selera.
7. **Rujukan pendek.** Hitung kalimat yang dibuka kata tunjuk di dalam paragraf, dan "itu" yang
   berdiri sendiri sebagai pengganti klausa sebelumnya (pola 37). Ganti dengan nama objek atau inti
   argumennya; pengulangan itu bukan kemubaziran.
8. **Ketepatan verba.** Tiga hal yang diperiksa: bentuk pasif pada subjek abstrak, pasangan
   aktif-pasif yang sepadan, dan kelaziman bentuk. Rincian dan tabelnya pada [verba](verba.md).
   Kesalahan verba lolos paling mudah karena kalimatnya tetap terbaca lancar.
9. **Kelaziman bentuk.** Di antara bentuk yang sah secara kaidah, pilih yang lazim pada naskah
   sejenis. Bila satu bentuk lolos kaidah tetapi terasa aneh, ubah konstruksinya, jangan paksakan
   katanya.
10. **Prosa terpotong.** Ukur badan naskah tanpa rekomendasi. Rata-rata kata per kalimat minimal 17,
   kalimat di atas 25 kata minimal 10 per 1000, dan di atas 35 kata minimal 2 per 1000. Bila di bawah
   ambang, gabungkan kalimat yang berhubungan. Ambang dan cara memperbaikinya pada [prosa](prosa.md).
11. **Rujukan dokumen bahan.** Nama, nomor, judul, atau nama berkas dokumen bahan (LHP, notisi,
    kertas kerja, matriks temuan) tidak boleh muncul. Yang boleh disebut hanya dokumen rujukan
    kriteria atau argumen dan dokumen objek (pola 33).
12. **Tanda baca perekat.** Hitung titik koma di badan argumen, harus nol. Periksa setiap titik dua,
    apakah ia mengantar pemerincian daftar atau menyambung klaim dengan bukti (pola 34).
   Pemeriksaan ini wajib bila bahan berbentuk matriks temuan, karena bentuk bahan menular ke naskah.
13. **"Bahwa" berlapis.** Hitung jumlah "bahwa" dalam satu kalimat; tiga atau lebih melanggar batas
    K2 pada [kedinasan](kedinasan.md) dan dihitung pola 35.
14. **Basa-basi kedinasan.** Hitung frasa daftar hitam pada [kedinasan](kedinasan.md) §5. Semua
    kemunculan di badan naskah adalah temuan (pola 36).
15. **Penulisan permukaan.** Periksa jabatan, instansi, peraturan, tanggal, angka, dan satuan terhadap
    tabel EYD V pada [kedinasan](kedinasan.md) §6. Pemeriksaan ini manual.

## Periksa sebelum menyerahkan

1. Apakah ada kalimat yang dapat dihapus tanpa menghilangkan fakta? (Kalimat yang menyebut ulang objek
   atau inti argumen untuk memulihkan konteks bukan calon hapus; pola 37.)
2. Apakah setiap paragraf dibuka dengan klaim, bukan dengan pengantar?
3. Apakah setiap angka disertai maknanya bagi pembaca?
4. Apakah masih ada kata dari daftar di atas yang muncul lebih dari sekali?
5. Apakah penanda keyakinan dan pernyataan batas masih utuh?
6. Apakah setiap butir rekomendasi masih terbaca sebagai tindakan yang dapat dilakukan?
7. Apakah ada penutup yang mengulang klaim di bagian yang sama? Bila ya, hapus.
8. Apakah bentuk antarbagian seragam? Baca kalimat pertama setiap bagian secara berurutan, lalu
   kalimat terakhirnya. Bila berpola, variasikan.
9. Apakah setiap paragraf tersambung ke paragraf sebelumnya lewat salah satu dari tiga jenis
   transisi pada [prosa](prosa.md)?
10. Apakah ada kalimat yang menyangkal penggolongan atau menyingkirkan alternatif tanpa menunjukkan
    buktinya?
11. Apakah setiap satuan argumen memuat keempat unsur AREL, termasuk reasoning? Periksa terutama
    benang yang kontrasnya terasa kuat: di situlah reasoning paling sering hilang.
12. Apakah kata mubazir pada daftar tertutup masih di atas lima per 1000 kata?
13. Apakah ada kalimat yang hanya mengumumkan akan menjelaskan sesuatu, termasuk yang memakai
    register santai seperti "berjalan begini" atau "alurnya seperti ini"?
14. Bila ada narasi mekanisme, apakah ia lolos keempat uji pada [prosa](prosa.md)?
15. Apakah ada verba pasif yang dipasangkan pada subjek abstrak, atau pasangan afiks yang tidak
    sepadan? Periksa dengan [verba](verba.md).
16. Apakah ada bentuk yang sah secara kaidah tetapi tidak lazim dipakai, sehingga terasa aneh?
17. Apakah setiap kalimat pertama satuan argumen menyatakan sesuatu yang dapat dibantah, termasuk
    ketika klaim itu dibawa angka?
18. Apakah ada kontras yang dilemahkan (pola 20), sisa obrolan (21), kewenangan pinjaman (22), ucapan
    yang terdengar dalam (23), tempelan penafsiran (24), atau judul bagian yang diulang (25)?
19. Apakah ada penilaian tanpa kriteria di badan argumen (pola 26)? Sebutkan tolok ukur setiap
    penilaian, atau ganti dengan keadaan yang dapat diperiksa.
20. Apakah ada kata pembatas yang menyelipkan penilaian (pola 27): baru, hanya, masih, belum,
    semata, sekadar? Periksa khusus "belum": yang diikuti penilaian dilarang, yang diikuti fakta
    yang dapat diperiksa dibiarkan.
21. Apakah ada kata keharusan di luar bagian rekomendasi (pola 28): perlu, harus, seharusnya,
    semestinya, hendaknya, diharapkan? Ganti dengan akibat yang timbul dari keadaan.
22. Apakah setiap paragraf dapat dibaca sendiri (pola 29)? Tutup paragraf sebelumnya, lalu baca.
    Bila objeknya tidak dapat disebut, ganti kata tunjuk dengan nama objeknya.
23. Apakah setiap pihak, unit, jabatan, dan dokumen disebut namanya (pola 30)? Sebutan umum seperti
    "perusahaan", "asesor", dan "laporan tersebut" tidak dipakai pada badan naskah.
24. Apakah setiap deret angka lintas tahun menyebut instrumen dan tahun buku yang dinilai, tanpa
    nama atau nomor dokumen bahan? Bila dua angka dalam satu deret berasal dari instrumen berbeda,
    pisahkan deretnya.
25. Apakah ada "karena itu" yang arahnya tidak terbaca (pola 31)? Hapus frasa itu, lalu tanya apakah
    pembaca masih tahu apa yang menyebabkan apa. Bila tidak, tulis arahnya eksplisit: "menyebabkan"
    untuk akibat, "disebabkan oleh" untuk sebab, "menunjukkan bahwa" untuk simpulan.
26. Apakah ada "disebabkan karena"? Ganti dengan "disebabkan oleh".
27. Apakah ada verba atribusi yang menggeser pelaku penilaian (pola 32): "mencatat" atau
    "mencatatkan" untuk temuan penilai? Tulis keadaan entitasnya langsung.
28. Apakah naskah menyebut nama, nomor, judul, atau nama berkas dokumen bahan (LHP, notisi, kertas
    kerja, matriks temuan)? Dokumen bahan tidak disebut; yang boleh disebut hanya dokumen rujukan
    kriteria atau argumen dan dokumen objek (pola 33).
29. Apakah ada titik koma di badan argumen, atau titik dua yang menyambung klaim dengan bukti?
    Titik koma harus nol, dan titik dua hanya untuk pemerincian daftar, label, atau kutipan
    (pola 34).
30. Apakah setiap kalimat lengkap, dengan subjek dan predikat, tanpa fragmen seperti "Sarana itu
    sebagian besar berdiri."? Register kedinasan menuntut kalimat lengkap.
31. Apakah pembuka formula ("Hasil pengawasan menunjukkan bahwa ...") dipakai paling banyak satu per
    benang, membawa klaim, dan tidak menyeragamkan semua benang (K1)?
32. Apakah "bahwa" tidak lebih dari dua dalam satu kalimat, dan "tersebut" atau "dimaksud" hanya
    dipakai di dalam kalimat dengan rujukan tunggal (K2, K3)?
33. Apakah pasif impersonal hanya dipakai pada kalimat lingkup, penilaian umum, batas, dan
    rekomendasi, bukan untuk menyembunyikan pelaku bernama (K4)?
34. Apakah penulisan jabatan, instansi, peraturan, tanggal, angka, dan satuan sudah sesuai tabel EYD V
    pada [kedinasan](kedinasan.md) §6?
35. Apakah ada kalimat yang merujuk argumen hanya dengan "itu", "hal itu", "penyebabnya", "keduanya",
    atau "selisihnya" (pola 37)? Sebut ulang objek atau inti argumennya; pengulangan itu bukan
    kemubaziran.
36. Apakah ada diksi kiasan yang menggantikan hubungan lugas (pola 38): berpijak, bertumpu, melekat,
    menjangkau, diserap, melahirkan, menelan, mengakar, membumi, pilar, tonggak? Ganti dengan
    berdasarkan, didasarkan pada, menjadi bagian dari, mencakup, dikaitkan dengan.
37. Apakah "itu" dipakai sebagai kata tunjuk pengganti "tersebut" (pola 39): ambang itu, susunan itu,
    peran itu? Ganti dengan "tersebut" bila rujukannya tunggal, atau ulangi nama objeknya; jangan
    menukar semua "itu" secara mekanis.
38. Apakah ada kata tugas yang dipangkas sehingga frasa bertumpuk tanpa hubungan (pola 40): "didukung
    basis data" tanpa "oleh", "disampaikan Direksi" tanpa "kepada", "terdiri tiga" tanpa "atas"?
39. Apakah nama pihak diletakkan di ujung kalimat sebagai keterangan "di [nama]" pada kalimat pasif
    (pola 41): "belum disajikan terpisah di JIEP"? Jadikan nama pihak subjek kalimat aktif.
40. Apakah dua kasus atau lebih ditulis berturut-turut tanpa penyambung pembanding (pola 42): "Pada
    X, ... Pada Y, ..."? Buka kalimat berikutnya dengan "sedangkan", "sementara itu", "berbeda
    dengan", atau "di sisi lain", sesuai hubungannya.
41. Apakah contoh ditempelkan tanpa penanda (pola 43): "tampak pada laporan tahunan, laporan
    triwulanan, dan berita acara"? Tambahkan "misalnya", "contohnya", "antara lain", atau "seperti",
    paling banyak satu penanda per benang.
42. Apakah "di" dipakai untuk pihak, objek, atau dokumen (pola 44): "di JIEP", "di perusahaan", "di
    pedoman"? Ganti dengan "pada"; "di" tetap untuk tempat fisik dan wilayah.
43. Apakah istilah asing yang dipakai eksplisit sudah dimiringkan pada setiap kemunculan (pola 45),
    sedang nama lembaga, nama resmi dokumen, dan singkatan resmi tidak dimiringkan?
44. Apakah "karena" dipakai untuk menyambung bukti, bukan sebab (pola 46)? Pakai "tampak pada",
    "tercermin pada", atau "ditunjukkan oleh" bila klausa sesudahnya hanya menunjukkan bukti.
45. Apakah akibat yang belum diuji ditulis sebagai fakta (pola 47): "keyakinan belum diberikan"
    padahal evaluasi belum dilakukan? Tulis "belum dapat dipastikan".
46. Apakah subjek abstrak dipersonifikasi (pola 48): "tindak lanjut rekomendasi tidak memiliki
    pihak yang memantau"? Ubah menjadi "tidak ada pemantauan atas ...".
47. Apakah istilah baku dipendekkan di sebagian kalimat (pola 49): "dasar keputusan" di samping
    "pengambilan keputusan", "kejadian" di samping "kejadian risiko"? Pakai istilah utuh.
48. Apakah "tahun penilaian" disebut tanpa tahunnya pada penyebutan pertama (pola 50)? Sebut
    tahunnya, lalu singkat pada penyebutan berikutnya.
49. Apakah paragraf Ringkasan Eksekutif dibuka dengan kalimat topik pendek tanpa aktor dan tanpa
    angka (pola 51)? Hapus kalimat itu, mulai dari keadaan yang menyebut aktor atau angkanya.
50. Apakah pengantar rekomendasi memuat uraian kewenangan yang panjang (pola 52)? Cukup sebut aktor
    penerima rekomendasi beserta singkatannya, lalu "agar:".
51. Apakah "seperti ini" dipakai menggantikan objek bernama (pola 53)? Ganti dengan nama objeknya
    atau "objek tersebut".
52. Apakah "ambang batas" dipendekkan menjadi "ambang" atau "ambang pemicu" (pola 54)? Pakai
    "ambang batas" utuh, dan "ambang batas pemicu" bila yang dimaksud nilai pemicu.
53. Apakah verba arah perubahan serasi dengan objeknya (bagian 11 pada [verba](verba.md)): "memperkuat
    keadaan" untuk keadaan yang memburuk seharusnya "memperburuk keadaan", "memperburuk simpulan"
    seharusnya "memperkuat simpulan"?

## Audit contoh di dalam skill

Contoh mengalahkan larangan. Penulis yang mengikuti skill ini menyerap bentuk dari contoh jauh lebih
cepat daripada dari daftar pola. Karena itu **setiap contoh di dalam skill wajib diaudit terhadap
seluruh aturan pada berkas ini dan pada [prosa](prosa.md) sebelum dipakai.**

Ini bukan kehati-hatian teoretis. Contoh pada skill ini pernah melanggar aturannya sendiri: satu
contoh memakai "bukan usianya, melainkan", dan satu contoh paragraf mekanisme dibuka dengan penanda
panggung lalu menceritakan keadaan normal. Keduanya ditemukan pembaca, bukan penulisnya.

Prosedur audit, dijalankan pada setiap contoh:

1. Jalankan seluruh daftar pola pada berkas ini terhadap contoh itu, satu per satu.
2. Jalankan empat uji narasi mekanisme pada [prosa](prosa.md) bila contohnya berbentuk mekanisme.
3. Jalankan uji "dapatkah kalimat ini dihapus tanpa kehilangan isi" pada setiap kalimat, kecuali
   kalimat yang menyebut ulang objek atau inti argumen untuk memulihkan konteks (pola 37); yang
   dibawanya konteks, bukan fakta baru.
4. Periksa apakah contoh memuat kata dari daftar tertutup kata mubazir.
5. Periksa apakah register contoh sesuai gerbang register, yaitu analitis formal yang padat dalam
register kedinasan. Contoh yang terlalu santai sama salahnya dengan contoh yang terlalu kaku.
6. Periksa setiap kata tunjuk pada contoh: apakah yang dirujuk objek atau argumen, dan apakah namanya
   disebut pada kalimat yang sama atau kalimat sebelumnya (pola 29, 30, 37).

Bila satu contoh gagal, perbaiki contohnya, jangan melonggarkan aturannya. Contoh yang gagal tetapi
dibiarkan akan mengajarkan pelanggaran kepada setiap pembaca berikutnya.

### Yang tidak ikut diaudit

Audit berlaku pada **contoh**, bukan pada teks aturan. Tiga hal ini dikecualikan dan tidak dihitung:

- Kata yang dikutip sebagai butir daftar, misalnya seluruh isi daftar tertutup kata mubazir dan semua
  contoh bentuk yang dihindari. Kata itu muncul justru karena sedang dilarang.
- Ungkapan yang menjadi satu kesatuan makna, misalnya "apa adanya" dan "seadanya". Kata "adanya" di
  dalamnya bukan kata mubazir.
- Kata yang menjadi bagian nama resmi, istilah teknis, atau kutipan peraturan.

Pengecualian ini perlu ditulis karena mengukur berkas aturan dengan alat yang dibuat dari aturan itu
sendiri akan selalu menghasilkan angka tinggi yang menyesatkan. Pada pengukuran pertama, `prosa.md`
menghasilkan 15,8 per 1000 kata, tiga kali ambang yang ia tetapkan sendiri. Setelah diperiksa, hanya
dua yang merupakan pemakaian nyata, dan keduanya diperbaiki. Sisanya kutipan.

## Uji pembaca

Butir-butir di atas diperiksa dari sisi penulis. Satu uji terakhir diperiksa dari sisi pembaca, dan
ini yang menentukan apakah naskah berguna.

Setelah membaca sekali, pembaca harus dapat menyebut tanpa membuka ulang:

1. Apa yang sebenarnya terjadi, dinyatakan dalam satu kalimat.
2. Mengapa itu terjadi, sampai akarnya.
3. Seberapa kuat buktinya, dan pada cakupan mana ia berlaku.
4. Apa yang tidak dapat disimpulkan dari naskah ini.
5. Siapa yang harus bertindak, dan apa yang harus ia lakukan.

Bila salah satu tidak dapat disebut, bagian yang memuatnya perlu ditulis ulang. Perhatikan bahwa uji
ini tidak menanyakan pilihan mana yang diambil. SHP bukan naskah pemilihan opsi; yang dituntut dari
pembaca adalah pemahaman dan tindak lanjut, bukan keputusan di antara alternatif.
