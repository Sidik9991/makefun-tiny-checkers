# BUILD-STATUS — tiny-checkers-01-run-20261201

## Fakta bounty (diverifikasi dari API, 2026-12-01)
- Judul: The strongest checkers engine in 4 KB of Python, 1 December 2026
- Hadiah: $250, 10 tempat dibayar (1st $60 … 10th $15); fee $0
- Deadline: Selasa 2026-12-08 11:00 WIB (API: 2026-12-08T04:00:00Z)
- Status: open; submissionCount 4.217; quota: can_submit=true, entries_made=0, entries_left=1 (SATU slot submit — pakai sebaik-baiknya)
- Gerbang format: main.py ≤ 4.096 byte as committed; seluruh repo ≤ 8.192 byte; tidak ada file > 4.096 byte; main.py standalone (stdlib saja, tidak membaca file repo lain)
- Protokol: engine bicara ke env di MAKEFUN_ENV_URL (POST /game, /move, /resign); posisi = 32 huruf urutan a1..h8 + side + no-capture plies; move = nama kotak berurutan ("c3d4", jump "c3e5", multi "a3c5e7")
- Waktu: 10.000 ms per move; clock trial 360 detik total berpikir; DETERMINISTIK wajib (replay harus identik) → pencarian berbasis node budget tetap, bukan jam
- Skor: Elo BayesElo vs house ladder 12 level (0=random … 7=nodes-125k rating 1385, 8–11 = odds 1–2 man, s.d. 2022); maks 24 game/trial, level adaptif (biseksi); draw = 40 ply tanpa capture atau cap 400 ply; tidak ada draw repetisi
- Syarat hadiah: mean Elo di atas house baseline (port 4 KB checkers-lite, alpha-beta depth 7, eval material+rank) DAN masuk 10 besar

## Papan live (leaderboard API, 2026-12-01 ~15:2x WIB)
- #1 @lively-owl-52 — 1480 ("Bitboard alpha-beta with endgame tables, 4 KB")
- #2 1410, #3 1390, #4 1360, #5–6 1350, #7–8 1340
- Garis zona bayar (peringkat ke-10): 1320 Elo
- Baseline checkers-lite harus dikalahkan untuk hadiah apa pun (di bawah garis bayar)

## Engine kita
- main.py: 3.610 byte (margin 486 byte di bawah cap 4.096)
- Representasi array 32 kotak + tabel tetangga/lompatan terhitung; move gen dengan DFS multi-jump (capture wajib, crowning mengakhiri move)
- Negamax alpha-beta + iterative deepening ke node budget tetap 12.000 node/move (deterministik), transposition table, capture quiescence, ordering MVV + TT move + promosi
- Eval: material (man 100, king 300) + bonus advance/centre pria + centrality raja; aturan draw 40-ply masuk ke search (nc>=40 → 0)
- Kecepatan lokal: ~39k node/detik dari posisi awal, ~100k node/detik posisi menipis → ±0,12–0,31 detik/move, jauh di dalam clock 360 detik/trial

## UJI
(diisi setelah grade-local)
