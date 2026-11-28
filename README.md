# NPC Decision-Making - Survival Game

Implementasi algoritma pengambilan keputusan NPC pada **Survival Game** menggunakan Python murni (tanpa library khusus). NPC mampu menentukan tindakan untuk bertahan hidup, menghadapi musuh, mengelola sumber daya, dan menyesuaikan perilaku sesuai perubahan kondisi.

## Struktur File dan Penjelasan

### 1. Decision Tree (`decision_tree.py`)
Menggunakan struktur pohon biner sederhana dengan dua class utama, yaitu `Action` dan `Decision`. Evaluasi dimulai dari `root` sampai mencapai aksi akhir:
- Jika `hp < 30`: cek `medkit > 0` -> `HEAL`, jika habis -> `RETREAT`.
- Jika `hp >= 30` dan `distance < 10`: cek `ammo > 0` -> `ATTACK`, jika habis -> `RELOAD`.
- Jika `distance >= 10`: cek `hunger > 60` -> `SCAVENGE`, jika tidak -> `PATROL`.

### 2. Behaviour Tree (`behaviour_tree.py`)
Menggunakan konsep status eksekusi `SUCCESS`, `FAILURE`, dan `RUNNING` dengan node `Condition`, `Action`, `Sequence`, dan `Selector`:
- `Sequence` menjalankan anak node secara berurutan dan berhenti jika ada yang `FAILURE` atau `RUNNING`.
- `Selector` mencoba alternatif dari prioritas tertinggi dan berhenti jika ada yang `SUCCESS` atau `RUNNING`.
- Urutan prioritas pada `root`: `HEAL` -> `RETREAT` -> `ATTACK` -> `RELOAD` -> `SCAVENGE` -> `PATROL`.

### 3. Fuzzy Logic (`fuzzy_logic.py`)
Mengubah nilai kondisi menjadi derajat keanggotaan pada rentang `0.0` sampai `1.0` menggunakan fungsi `clamp`, fungsi kesehatan (`low_health`, `medium_health`, `high_health`), jarak musuh (`enemy_near`, `enemy_far`), dan kelaparan (`high_hunger`).
- Kekuatan aturan dihitung dengan operator `min` untuk menentukan skor aksi `RETREAT`, `DEFEND`, `ATTACK`, dan `SCAVENGE`.
- Jika semua skor `0`, NPC memilih `PATROL`.
- Jika terdapat nilai skor yang sama, keputusan diambil berdasarkan tabel `priority`.

### 4. Markov System (`markov_system.py`)
Menentukan perpindahan state NPC secara probabilistik berdasarkan state saat ini dengan empat state: `PATROL`, `SCAVENGE`, `ATTACK`, dan `RETREAT`.
- Simulasi perubahan state selama 10 langkah menggunakan `random.choices` sesuai bobot pada matriks `transition`.
- Perhitungan distribusi probabilitas 5 langkah ke depan dibuat menggunakan perkalian vektor-matriks dengan loop Python biasa tanpa library eksternal.

## Cara Menjalankan

Pastikan Python 3 sudah terpasang, lalu jalankan masing-masing file dari terminal:

```bash
python decision_tree.py
python behaviour_tree.py
python fuzzy_logic.py
python markov_system.py
```
