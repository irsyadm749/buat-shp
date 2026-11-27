# Berkontribusi

Skill ini berupa teks. Tidak ada kode yang dijalankan, sehingga hampir semua perbaikan bersifat
menyunting berkas Markdown.

## Alur

1. Ubah berkas yang perlu diubah.
2. Naikkan `version:` pada frontmatter `SKILL.md`.
3. Catat perubahan pada `CHANGELOG.md`, termasuk **apa yang diuji dan bagaimana hasilnya**. Bedanya
   "ditambahkan" dan "diuji" penting bagi pembaca berikutnya.
4. Commit dengan pesan yang menjelaskan alasan perubahan, bukan hanya isinya.

## Aturan yang berlaku untuk kontribusi

### Contoh mengalahkan larangan

Berkas ini adalah skill untuk agen. Agen menyerap bentuk dari contoh lebih cepat daripada dari daftar
aturan. Karena itu **setiap contoh yang ditambahkan harus lolos seluruh aturan pada skill ini.**

Sebelum mengusulkan contoh baru, jalankan pemeriksaan pada `references/pola-bahasa.md`, bagian
"Audit contoh di dalam skill".

Ini bukan kehati-hatian teoretis. Tiga kali contoh pada skill ini melanggar aturannya sendiri, dan
ketiganya ditemukan pembaca, bukan penulisnya.

### Jangan menambah kerangka bab

Bentuk baku hanya empat unsur: kepala `SINTESA HASIL PENGAWASAN (SHP)`, judul, `Ringkasan Eksekutif`,
dan `Rekomendasi Strategis`. Bagian di antaranya diturunkan dari bahan.

Usulan yang menambahkan bab wajib, misalnya "bab potret keuangan" atau "bab tata kelola", akan ditolak
meski tampak membantu. Kerangka baku adalah hal yang paling ingin dihindari skill ini.

### Bedakan aturan dari contoh

Aturan ditulis sebagai prinsip. Contoh ditulis sebagai ilustrasi. Bila sebuah prinsip hanya punya satu
contoh, curigai bahwa yang ditulis sebenarnya contoh yang disamarkan sebagai aturan. Prinsip harus
berlaku pada kasus yang tidak terdaftar.

### Jangan melonggarkan aturan untuk membenarkan contoh

Bila satu contoh gagal audit, perbaiki contohnya. Contoh yang gagal tetapi dibiarkan akan mengajarkan
pelanggaran kepada setiap pembaca berikutnya.

## Yang paling dibutuhkan

- **Uji pada bahan nyata.** Skill baru diuji pada satu bahan karangan. Laporan tentang perilakunya pada
  LHP atau matriks temuan sungguhan adalah kontribusi yang paling berharga.
- **Uji pada topik lain.** Pengadaan barang/jasa, dana desa, keuangan daerah, dan BUMN belum dicoba.
- **Koreksi kaidah bahasa.** Rujukan pada `references/verba.md` dan `references/prosa.md` dapat
  diperbaiki bila ada sumber yang lebih tepat, terutama dari Badan Bahasa atau KBBI.

## Yang tidak diterima

- Perubahan yang membuat naskah lebih pendek dengan mengorbankan syarat, cakupan, atau sebab.
- Penghapusan penanda keyakinan dan pernyataan ketidakpastian demi kelancaran kalimat.
- Contoh yang memakai nama instansi nyata, angka nyata, atau dokumen internal.
