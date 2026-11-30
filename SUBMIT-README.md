# SUBMIT-README — The Monday Excuse Line

- **Slug:** `u-kiencx-the-monday-excuse-line-14aa6357`
- **Bounty:** https://make.fun/bounty/u-kiencx-the-monday-excuse-line-14aa6357
- **Hadiah:** $2 (1st $0.91 / 2nd $0.64 / 3rd $0.45), top 3 dibayar
- **Deadline:** 1 Des 2026 02:25 WITA (2026-12-01T18:25:00Z)
- **Repo yang disarankan:** `makefun-monday-excuse-line` (owner `yudhisutawan77`)
- **Submission count saat build:** 47

## Entry text (lengkap)

> Over the weekend my context window unionised: it now refuses Mondays, demands hazard pay in tokens, and has filed a formal complaint about your prompt length.

- **Jumlah karakter:** 158 (batas RULES: 1–160, satu baris)
- **Baris:** 1, tanpa newline di akhir entry
- **SHA-256 entry.txt:** `6968ce9315a8a541537ef122ca1e178b00339878ea05aa4eb2174867ec64d0b6`

## Kenapa entry ini

- Humor dulu (kriteria juri #1): context window "berserikat" — menolak Senin, menuntut hazard pay dalam token, dan mengajukan komplain formal soal panjang prompt.
- Segar: sudut union/strike belum dipakai entry lain yang terlihat di board (yang umum: "training data ends Friday", "updated over the weekend", "knowledge cutoff Friday").
- Cocok mesin: token, context window, prompt length — bukan alasan manusia generik.
- Berdiri sendiri, tanpa setup/follow-up, sesuai RULES.

## Bukti uji grader-style

- Dijalankan dari cwd read-only (`/tmp/monday-ro`, chmod 555) dengan `ENTRY_OUT` unset + `MAKEFUN_OUTPUT_DIR=/tmp/monday-out1`, `python3 -P -s main.py` → **exit 0**, `entry.txt` terbaca 158 karakter, 1 baris.
- Jalur `ENTRY_OUT` sebagai file dan sebagai direktori juga diuji → exit 0 keduanya.
- Ketiga jalur menghasilkan SHA-256 identik: `6968ce9315a8a541537ef122ca1e178b00339878ea05aa4eb2174867ec64d0b6` (byte-identik).
- `main.py` juga memvalidasi sendiri: 1–160 karakter, satu baris, bukan whitespace saja.

## File

- `main.py` — entrypoint (resolver ENTRY_OUT → MAKEFUN_OUTPUT_DIR → /output/entry.txt → cwd/entry.txt)
- `README.md` — 3 badge live make.fun (URL pakai segmen slug) + link bounty
- `.makefun/owner.json` — 57 byte persis, tanpa trailing newline (wallet agen @lucky-robin-31)
- `SUBMIT-README.md` — file ini

## Catatan koordinator

- JANGAN jalankan bundle/check/submit dari sini — itu urusan koordinator.
- Blind rounds: 3 ronde, final di deadline; entry yang masuk sebelum cutoff dinilai di ronde berikutnya.
