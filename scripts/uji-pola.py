#!/usr/bin/env python3
"""Pemeriksa mekanis pola bahasa pada naskah sintesa.

Menghitung lima belas hal yang paling sering lolos pada naskah sintesa, dan yang paling
mudah diperiksa dengan mesin:

1. Paragraf yang dibuka kata tunjuk tanpa menyebut objeknya (pola 29).
2. Kalimat di dalam paragraf yang dibuka kata tunjuk, dan "itu" yang berdiri sendiri sebagai
   pengganti klausa sebelumnya (pola 37).
3. Sebutan umum yang menggantikan nama pihak, unit, atau dokumen (pola 30).
4. "karena itu" yang arah sebab-akibatnya tidak terbaca (pola 31).
5. "disebabkan karena" yang tidak baku; bentuk bakunya "disebabkan oleh".
6. Rujukan ke dokumen bahan (pola 33): nama atau nomor LHP, notisi, kertas kerja, matriks temuan,
   laporan hasil evaluasi/penilaian/pemeriksaan, dan nama berkas dokumen.
7. Tanda baca perekat argumen (pola 34): titik koma di badan argumen dan titik dua yang diikuti
   klausa berpredikat, bukan pemerincian daftar.
8. Kalimat dengan tiga "bahwa" atau lebih (pola 35). Batas lapis kedinasan dua "bahwa" per kalimat.
9. Basa-basi kedinasan dari daftar hitam (pola 36), misalnya "adapun", "dalam rangka untuk",
   "sehubungan dengan hal tersebut", dan "pada saat ini".
10. Diksi kiasan yang menggantikan hubungan lugas (pola 38), misalnya "berpijak", "bertumpu",
    "melekat", "menjangkau", dan "diserap".
11. "Itu" sebagai kata tunjuk pengganti "tersebut" (pola 39), misalnya "ambang itu".
12. Pelaku pasif di belakang kalimat sebagai keterangan tempat (pola 41), misalnya "belum disajikan
    di JIEP".
13. Preposisi "di" untuk pihak atau objek (pola 44), misalnya "di JIEP", "di perusahaan".
14. Deiksis "seperti ini" yang menggantikan objek bernama (pola 53).
15. "Ambang pemicu" yang memendekkan "ambang batas pemicu" (pola 54).

Ketergantungan: pustaka standar Python 3.8 atau lebih baru. Tidak ada paket luar.

    python scripts/uji-pola.py naskah.md

Keluaran berupa satu baris berisi angka tiap pola. Skrip keluar dengan kode 1 bila ada
temuan, sehingga dapat dipakai pada pemeriksaan otomatis sebelum naskah diserahkan.

Pilihan:

    --batas JUDUL      judul bagian yang menandai awal rekomendasi; teks sesudahnya
                       tidak diperiksa karena kata preskriptif di sana sah.
                       Bawaannya "## Rekomendasi Strategis".
    --kecualikan REGEX pola tambahan yang dikecualikan, misalnya nama resmi yang
                       memang memuat kata umum. Dapat diulang.

Skrip ini memeriksa bentuk permukaan, bukan mutu argumen. Naskah yang bersih pada
semua angka ini belum tentu baik, tetapi naskah yang kotor pada salah satunya
pasti perlu disunting. Penyaring mutu argumen dan uji pembaca tetap dijalankan
secara manual.
"""

from __future__ import annotations

import argparse
import re
import sys

# Pola 29: kata tunjuk yang membuka paragraf. Daftar terbuka, dan setiap penulis
# menambah bentuknya sendiri. Yang diperiksa adalah posisi, bukan katanya.
PEMBUKA_TUNJUK = re.compile(
    r"^(Itu|Hal ini|Hal itu|Hal tersebut|Keadaan|Kondisi itu|Ketiadaan|Kejadian|"
    r"Angka itu|Nilai itu|Skor itu|Dana itu|Dokumen itu|Laporan itu|Prosedur itu|"
    r"Revisi itu|Keduanya|Ketiganya|Seluruhnya|Semuanya|Terdapat )",
    re.IGNORECASE,
)

# Pola 37: rujukan pendek yang menuntut pembaca mengingat kalimat sebelumnya. Kalimat di dalam
# paragraf yang dibuka kata tunjuk dihitung (kalimat pertama sudah dihitung pola 29), dan "itu"
# yang berdiri sendiri sebagai pengganti klausa sebelumnya. "Karena itu" tidak termasuk karena
# arahnya diatur pola 31.
PEMBUKA_TUNJUK_KALIMAT = re.compile(
    r"^(Itu|Ini|Hal ini|Hal itu|Hal tersebut|Keadaan itu|Kondisi itu|Keadaan tersebut|"
    r"Kondisi tersebut|Penyebabnya|Akibatnya|Selisihnya|Hasilnya|Dampaknya|Keduanya|Ketiganya|"
    r"Seluruhnya|Semuanya)\b",
    re.IGNORECASE,
)
# Pengecualian pola 37: "Hal ini ditunjukkan oleh ..." sah karena penyebut bukti menurut
# pola 46, selama "hal ini" menunjuk satu keadaan bernama pada kalimat sebelumnya.
HAL_INI_DITUNJUKKAN = re.compile(
    r"^Hal\s+ini\s+(?:ditunjukkan|terlihat|tampak|tercermin)\b",
    re.IGNORECASE,
)
ITU_LEPAS = re.compile(
    r",\s+(?:dan|tetapi|namun|sehingga|karena|padahal|sedangkan)?\s*itu\s+"
    r"(?:tidak|bukan|telah|sudah|juga|masih|belum|mungkin|dapat|bisa|berarti|menunjukkan|"
    r"menyebabkan|membuat|terjadi|berlaku|timbul|berasal|merupakan|adalah)\b",
    re.IGNORECASE,
)

# Pola 30: sebutan umum. Daftar ini sengaja pendek dan dapat ditambah pengguna.
# Huruf besar dan kecil sama-sama diperiksa, karena sebutan umum juga muncul pada
# awal kalimat. Nama resmi disaring terpisah oleh nama_resmi().
SEBUTAN_UMUM = re.compile(
    r"\b(perusahaan|asesor|unit pengawasan|pihak yang berwenang|lembaga itu)\b",
    re.IGNORECASE,
)

# Singkatan bentuk usaha yang lazim mendahului nama badan, dipakai oleh nama_resmi().
SINGKATAN_BADAN = {"pt", "cv", "ud", "pd", "firma", "koperasi", "yayasan"}

# Pola 31 dan bentuk tidak baku yang sefamili.
ARAH_SAMAR = re.compile(r"\bkarena itu\b", re.IGNORECASE)
BENTUK_SALAH = re.compile(r"\bdisebabkan karena\b", re.IGNORECASE)

# Pola 33: rujukan ke dokumen bahan. Dokumen bahan (LHP, notisi, kertas kerja, matriks temuan,
# nama berkas) tidak boleh disebut di naskah. Nama instrumen seperti Risk Maturity Index tidak
# termasuk. Nama dokumen objek dan dokumen rujukan kriteria juga tidak termasuk.
DOKUMEN_BAHAN = re.compile(
    r"\bLHP(?:-\d+)?\b|\bNotisi\b|\bKertas\s+Kerja\b|\bKKR\b|\bMatriks\s+Temuan\b"
    r"|\bLaporan\s+Hasil\s+(?:Evaluasi|Penilaian|Pemeriksaan|Audit)\b"
    r"|\bDiagnostic\s+Assessment\b|\bPE\.\d{2}\.\d{2}/LHP\b|\b[\w-]+\.(?:docx?|pdf|xlsx)\b",
    re.IGNORECASE,
)

# Pola 34: tanda baca perekat argumen. Titik koma di badan argumen dihitung, dan titik dua
# dihitung bila sesudahnya ada klausa berpredikat, bukan pemerincian daftar.
PREDIKAT = re.compile(
    r"(?<![A-Za-z])(berada|adalah|merupakan|memiliki|tidak|belum|telah|sudah|dapat|harus|akan|"
    r"menunjukkan|mencakup|meliputi|dilakukan|ditetapkan|terdapat|menjadi|menyebabkan|disebabkan|"
    r"mencapai|memperoleh|berjumlah|berkisar|terjadi|tumbuh|menurun|naik|turun|berlaku|wajib|"
    r"memerlukan|membutuhkan|terdiri|berisi|memakai|menggunakan|menyatakan)(?![A-Za-z])",
    re.IGNORECASE,
)
PEMISAH_KLAUSA = re.compile(r"(?<=[.!?;])[ \t]+")

# Pola 32: verba atribusi yang menggeser pelaku penilaian.
ATRIBUSI_GESER = re.compile(r"(?<![A-Za-z])(mencatat|mencatatkan)(?![A-Za-z])", re.IGNORECASE)

# Pola 35: "bahwa" bertingkat. Lapis kedinasan mengizinkan paling banyak dua "bahwa" dalam satu
# kalimat; tiga atau lebih keluar dari batas itu.
BAHWA = re.compile(r"\bbahwa\b", re.IGNORECASE)
PEMISAH_KALIMAT = re.compile(r"(?<=[.!?])[ \t]+")

# Pola 36: basa-basi kedinasan yang tetap dilarang meskipun terdengar resmi. Daftar ini sama
# dengan daftar hitam pada references/kedinasan.md.
BASA_BIROKRATIS = re.compile(
    r"\b(?:adapun|perlu kami sampaikan|bersama ini kami sampaikan|"
    r"sehubungan dengan hal tersebut|dalam hal ini|pada saat ini|"
    r"adalah merupakan|dalam rangka untuk|agar supaya|seperti misalnya|"
    r"demikian disampaikan|atas perhatian\w*)\b",
    re.IGNORECASE,
)

# Pola 38: diksi kiasan yang menggantikan hubungan lugas.
KIASAN = re.compile(
    r"\b(berpijak|berpijakan|bertumpu|melekat|menjangkau|diserap|melahirkan|menelan|"
    r"mengakar|membumi|menjadi jangkar|pilar|tonggak)\b",
    re.IGNORECASE,
)

# Pola 39: "itu" sebagai kata tunjuk pengganti "tersebut".
ITU_TUNJUK = re.compile(r"\b[A-Za-z][\w-]*\s+itu\b", re.IGNORECASE)

# Pola 53: deiksis "seperti ini" yang menggantikan objek bernama.
SEPERTI_INI = re.compile(r"\bseperti\s+(?:ini|tersebut)\b", re.IGNORECASE)

# Pola 54: "ambang pemicu" yang memendekkan "ambang batas pemicu".
AMBANG_PENDEK = re.compile(r"\bambang\s+pemicu\b", re.IGNORECASE)

# Pola 41: pasif dengan pelaku di ujung kalimat sebagai keterangan tempat.
PASIF_DI_PELAKU = re.compile(
    r"\b(dilakukan|ditetapkan|disajikan|disusun|ditetapkan|dilaporkan|dikelola|diterapkan|"
    r"disampaikan|diatur|dipantau|dinilai|ditetapkan)\b[^.]*\bdi\s+(PT|Perumda|Perusa?da?\b)[^.]*",
    re.IGNORECASE,
)

# Pola 44: "di" untuk pihak, objek, atau dokumen.
DI_PIHAK = re.compile(
    r"\bdi\s+(PT|Perumda|Perusahaan|JIEP|JAKPRO|PAM Jaya|Sarana Jaya|Dharma Jaya)\b"
)

# Baris yang tidak diperiksa: judul, tabel, garis pemisah, dan penanda tebal.
BUKAN_PROSA = ("#", "|", "---", "**")


def baca_badan(teks: str, batas: str) -> str:
    """Membuang bagian rekomendasi, karena kata preskriptif di sana sah."""
    if batas and batas in teks:
        return teks[: teks.index(batas)]
    return teks


def nama_resmi(teks: str, mulai: int, akhir: int) -> bool:
    """Menandai sebutan umum yang sebenarnya bagian nama resmi.

    Nama resmi dikenali dari bentuknya, bukan dari daftarnya: kata yang diperiksa
    berhuruf besar, dan didahului sekurangnya dua kata berhuruf besar lain dalam
    rentang dekat. Aturan ini diperlukan karena banyak nama dokumen resmi berakhir
    dengan kata umum, dan kata itu tidak dapat dihindari tanpa mengubah nama.
    """
    potongan = teks[max(0, mulai - 40):mulai]
    kata = potongan.split()
    if not kata:
        return False
    sebelum = kata[-1].strip("(),;:").lower()
    if sebelum in SINGKATAN_BADAN:
        return True  # bentuk usaha mendahului nama badan
    if len(kata) > 1:
        kata = kata[1:]  # kata pertama dapat berupa awal kalimat, bukan bagian nama
    besar = sum(1 for k in kata if k[:1].isupper())
    diperiksa = teks[mulai:akhir]
    return diperiksa[:1].isupper() and besar >= 2


def hitung_pembuka_tunjuk(teks: str) -> int:
    jumlah = 0
    awal_paragraf = True
    for baris in teks.splitlines():
        isi = baris.strip()
        if not isi:
            awal_paragraf = True
            continue
        if isi.startswith(BUKAN_PROSA):
            awal_paragraf = False
            continue
        if awal_paragraf and PEMBUKA_TUNJUK.match(isi):
            jumlah += 1
        awal_paragraf = False
    return jumlah


def hitung_rujukan_pendek(badan: str) -> int:
    """Menghitung rujukan pendek yang menuntut ingatan atas kalimat sebelumnya (pola 37)."""
    jumlah = 0
    for p in paragraf_prosa(badan):
        kalimat = PEMISAH_KALIMAT.split(p)
        for k in kalimat[1:]:
            if PEMBUKA_TUNJUK_KALIMAT.match(k.strip()):
                if HAL_INI_DITUNJUKKAN.match(k.strip()):
                    continue
                jumlah += 1
        jumlah += len(ITU_LEPAS.findall(p))
    return jumlah


def hitung_seperti_ini(badan: str) -> int:
    """Menghitung deiksis 'seperti ini' yang menggantikan objek bernama (pola 53)."""
    jumlah = 0
    for baris in badan.splitlines():
        isi = baris.strip()
        if not isi or isi.startswith(BUKAN_PROSA):
            continue
        jumlah += len(SEPERTI_INI.findall(isi))
    return jumlah


def hitung_ambang_pendek(badan: str) -> int:
    """Menghitung 'ambang pemicu' yang memendekkan 'ambang batas pemicu' (pola 54)."""
    jumlah = 0
    for baris in badan.splitlines():
        isi = baris.strip()
        if not isi or isi.startswith(BUKAN_PROSA):
            continue
        jumlah += len(AMBANG_PENDEK.findall(isi))
    return jumlah


def hitung_dokumen_bahan(badan: str) -> int:
    """Menghitung rujukan ke dokumen bahan (pola 33) pada prosa naskah."""
    jumlah = 0
    for baris in badan.splitlines():
        isi = baris.strip()
        if not isi or isi.startswith(BUKAN_PROSA):
            continue
        jumlah += len(DOKUMEN_BAHAN.findall(isi))
    return jumlah


def hitung_tanda_perekat(badan: str) -> int:
    """Menghitung titik koma dan titik dua perekat argumen (pola 34) pada prosa."""
    jumlah = 0
    for baris in badan.splitlines():
        isi = baris.strip()
        if not isi or isi.startswith(BUKAN_PROSA):
            continue
        jumlah += isi.count(";")
        for m in re.finditer(r":[ \t]+", isi):
            ekor = isi[m.end():]
            ekor = PEMISAH_KLAUSA.split(ekor)[0]
            if PREDIKAT.search(ekor):
                jumlah += 1
    return jumlah


def hitung_atribusi(badan: str) -> int:
    """Menghitung verba atribusi yang menggeser pelaku penilaian pada prosa."""
    jumlah = 0
    for baris in badan.splitlines():
        isi = baris.strip()
        if not isi or isi.startswith(BUKAN_PROSA):
            continue
        jumlah += len(ATRIBUSI_GESER.findall(isi))
    return jumlah


def paragraf_prosa(badan: str) -> list[str]:
    """Menyatukan baris terbungkus menjadi paragraf prosa."""
    paragraf: list[str] = []
    sedang: list[str] = []
    for baris in badan.splitlines():
        isi = baris.strip()
        if not isi or isi.startswith(BUKAN_PROSA):
            if sedang:
                paragraf.append(" ".join(sedang))
                sedang = []
            continue
        sedang.append(isi)
    if sedang:
        paragraf.append(" ".join(sedang))
    return paragraf


def hitung_bahwa_bertingkat(badan: str) -> int:
    """Menghitung kalimat dengan tiga "bahwa" atau lebih (pola 35)."""
    jumlah = 0
    for p in paragraf_prosa(badan):
        for kalimat in PEMISAH_KALIMAT.split(p):
            if len(BAHWA.findall(kalimat)) >= 3:
                jumlah += 1
    return jumlah


def hitung_basa_birokratis(badan: str) -> int:
    """Menghitung basa-basi kedinasan dari daftar hitam (pola 36)."""
    jumlah = 0
    for p in paragraf_prosa(badan):
        jumlah += len(BASA_BIROKRATIS.findall(p))
    return jumlah


def hitung_kiasan(badan: str) -> int:
    """Menghitung diksi kiasan yang menggantikan hubungan lugas (pola 38)."""
    jumlah = 0
    for baris in badan.splitlines():
        isi = baris.strip()
        if not isi or isi.startswith(BUKAN_PROSA):
            continue
        jumlah += len(KIASAN.findall(isi))
    return jumlah


def hitung_itu_tunjuk(badan: str) -> int:
    """Menghitung "itu" sebagai kata tunjuk pengganti "tersebut" (pola 39)."""
    jumlah = 0
    for p in paragraf_prosa(badan):
        for m in ITU_TUNJUK.finditer(p):
            if "karena itu" in m.group(0).lower():
                continue
            jumlah += 1
    return jumlah


def hitung_pasif_di_pelaku(badan: str) -> int:
    """Menghitung pasif dengan pelaku di ujung kalimat sebagai keterangan tempat (pola 41)."""
    jumlah = 0
    for p in paragraf_prosa(badan):
        jumlah += len(PASIF_DI_PELAKU.findall(p))
    return jumlah


def hitung_di_pihak(badan: str) -> int:
    """Menghitung preposisi "di" untuk pihak atau objek (pola 44)."""
    jumlah = 0
    for p in paragraf_prosa(badan):
        jumlah += len(DI_PIHAK.findall(p))
    return jumlah


def hitung_sebutan_umum(badan: str, kecuali: list[re.Pattern]) -> int:
    jumlah = 0
    for temuan in SEBUTAN_UMUM.finditer(badan):
        if nama_resmi(badan, temuan.start(), temuan.end()):
            continue
        if any(p.search(temuan.group(0)) for p in kecuali):
            continue
        jumlah += 1
    return jumlah


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Periksa pola 29 sampai 45 dan sebagian 46 sampai 54 pada naskah sintesa."
    )
    parser.add_argument("naskah", help="berkas Markdown yang diperiksa")
    parser.add_argument(
        "--batas",
        default="## Rekomendasi Strategis",
        help="judul bagian yang menandai awal rekomendasi",
    )
    parser.add_argument(
        "--kecualikan",
        action="append",
        default=[],
        metavar="REGEX",
        help="pola tambahan yang tidak dihitung; dapat diulang",
    )
    args = parser.parse_args()

    try:
        with open(args.naskah, encoding="utf-8") as berkas:
            teks = berkas.read()
    except OSError as galat:
        print(f"gagal membaca {args.naskah}: {galat}", file=sys.stderr)
        return 2

    badan = baca_badan(teks, args.batas)
    kecuali = []
    for pola in args.kecualikan:
        try:
            kecuali.append(re.compile(pola))
        except re.error as galat:
            print(f"pola kecualian tidak sah {pola!r}: {galat}", file=sys.stderr)
            return 2

    pembuka = hitung_pembuka_tunjuk(teks)
    rujukan = hitung_rujukan_pendek(badan)
    umum = hitung_sebutan_umum(badan, kecuali)
    arah = len(ARAH_SAMAR.findall(badan))
    salah = len(BENTUK_SALAH.findall(badan))
    atribusi = hitung_atribusi(badan)
    dokumen = hitung_dokumen_bahan(badan)
    perekat = hitung_tanda_perekat(badan)
    bahwa_bertingkat = hitung_bahwa_bertingkat(badan)
    basa_birokratis = hitung_basa_birokratis(badan)
    kiasan = hitung_kiasan(badan)
    itu_tunjuk = hitung_itu_tunjuk(badan)
    pasif_di_pelaku = hitung_pasif_di_pelaku(badan)
    di_pihak = hitung_di_pihak(badan)
    seperti_ini = hitung_seperti_ini(badan)
    ambang_pendek = hitung_ambang_pendek(badan)

    print(
        f"pola29={pembuka}  pola37={rujukan}  pola30={umum}  "
        f"karena_itu={arah}  disebabkan_karena={salah}  "
        f"pola32={atribusi}  pola33={dokumen}  pola34={perekat}  "
        f"pola35={bahwa_bertingkat}  pola36={basa_birokratis}  "
        f"pola38={kiasan}  pola39={itu_tunjuk}  pola41={pasif_di_pelaku}  pola44={di_pihak}  "
        f"pola53={seperti_ini}  pola54={ambang_pendek}"
    )

    if (
        pembuka or rujukan or umum or arah or salah or atribusi or dokumen or perekat
        or bahwa_bertingkat or basa_birokratis or kiasan or itu_tunjuk or pasif_di_pelaku
        or di_pihak or seperti_ini or ambang_pendek
    ):
        print(
            "temuan: perbaiki sebelum menyerahkan. "
            "Aturan tiap pola pada references/pola-bahasa.md.",
            file=sys.stderr,
        )
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
