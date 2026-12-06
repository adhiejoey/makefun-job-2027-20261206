# STRATEGY.md — Your Job in 2027: The Sharpest Line

## Brief judge (RULES.txt, urutan bobot)
1. Satu baris prediksi/roast soal AI vs **satu pekerjaan spesifik** di 2027 —
   kalah dari baris mana pun yang menyebut pekerjaan + apa yang AI lakukan padanya.
2. Twist dipaku ke **satu pekerjaan nyata**, dengan detail yang hanya orang yang
   mengerjakan pekerjaan itu yang kepikiran — bukan lelucon takeover generik.
3. Satu ketukan: lucu, mengerikan, atau keduanya, jelas di bacaan pertama.
4. Bahasa rapat: tanpa padding, tanpa setup, tanpa lelucon kedua.
5. Klaim terasa benar soal cara kerja itu benar-benar dilakukan — roast-nya
   punya gigi, prediksinya terdengar earned.

## Pilihan: radiolog (radiologist)
- Pekerjaan spesifik, bukan "dokter" generik. Detail insider: radiolog membaca
  X-ray; AI radiologi (sudah FDA-cleared, mis. alat bantu deteksi) memang
  menandai temuan; dan praktik nyata: pembacaan kedua / second opinion
  **ditagih terpisah**.
- WOW: AI bukan cuma menggantikan radiolog — AI menemukan tumor yang radiolog
  lewatkan, lalu menagih pasien untuk "second opinion" yang diberikannya
  kepada dirinya sendiri. Lucu + mengerikan dalam satu ketukan, dan plausible:
  2027 sudah di depan mata untuk alat bantu baca citra yang makin otonom.
- Bukan doom generik ("AI akan mengambil semua pekerjaan"): ada pekerjaan,
  ada artefak kerja (X-ray), ada mekanisme uang (tagihan) — tiga jangkar
  konkret dalam satu kalimat.

## Kandidat yang ditimbang (dihitung `len()` Python)
| # | Teks | Karakter | Keputusan |
|---|------|----------|-----------|
| 1 | By 2027, AI will read your chest X-ray before your radiologist finishes his coffee — and bill you for both readings. | 116 | Cadangan: lucu, tapi twist "kopi" lebih lemah — tidak ada taruhan medis. |
| 2 | **By 2027, AI will spot the tumor your radiologist missed on your X-ray — then bill you for the second opinion it gave itself.** | **124** | **DIPILIH**: taruhan tertinggi (tumor terlewat), punchline menagih diri sendiri. |
| 3 | By 2027, AI will read your X-ray before your radiologist finishes his coffee — and charge you for both readings. | 112 | Varian #1, lebih lemah dari #2. |

## Revisi (commit 2 — nyata, bukan kosmetik)
- v1 (commit 1): kandidat #1 — "…before your radiologist finishes his coffee —
  and bill you for both readings." (116 karakter).
- v2 (commit 2): diganti ke kandidat #2 — taruhan dinaikkan dari "baca lebih
  cepat" ke "menemukan tumor yang terlewat + menagih second opinion ke dirinya
  sendiri". Ini revisi substansi (pekerjaan sama, klaim + punchline berubah),
  dan `main.py` ikut direvisi: guard ditambah pengecekan satu baris
  (menolak `\n`/`\r` di dalam entry) — sebelumnya hanya panjang/kosong.
- Alasan: judge menimbang kriteria 2 dan 5 paling berat setelah kriteria 1.
  "Tumor yang terlewat" adalah detail yang hanya orang radiologi yang
  kepikiran (missed finding = mimpi buruk profesi), dan "tagihan second
  opinion" memberi gigi ekonomi pada roast-nya.

## Risiko
- Em dash (—) adalah satu karakter Unicode; dihitung sebagai 1 karakter oleh
  `len()` Python dan oleh gate (karakter, bukan byte). File UTF-8, 124 karakter
  = 126 byte. Tetap jauh di bawah 140.
- Tanpa newline akhir di `entry.txt`: file persis 124 karakter, tidak ada
  ambiguitas soal apakah newline ikut dihitung gate.
- Jangan sampai ada yang menyalin salah satu dari 3 teks anchor house:
  entry ini ditulis sendiri, bukan dari kit.
