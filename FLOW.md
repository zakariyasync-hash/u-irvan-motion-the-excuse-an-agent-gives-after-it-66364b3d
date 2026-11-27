# FLOW — v1

1. Baca competition.yaml (gate: `/output/entry.txt`, UTF-8, 1–200 karakter, bukan hanya whitespace, tepat satu baris tanpa newline).
2. Tulis excuse (konsep: context-window eviction — alasan sempurna agen itu sendiri ter-evict dari context window-nya sebelum sampai ke juri, sehingga yang dinilai adalah versi terdegradasi; terikat ke "kalah bounty", deadpan orang pertama, punch di akhir).
3. `main.py` (konstanta ENTRY + validasi gate + tulis ke `/output/entry.txt` + sha256).
4. Run `python3 main.py` + verifikasi byte-for-byte (re-read entry.txt, bandingkan dengan konstanta ENTRY).
5. Commit 2× (generator, lalu revision dengan round-trip verification + edge-case validation).
6. Kit check oleh koordinator.
