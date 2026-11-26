# Markov System untuk NPC Survival Game
# Perpindahan state ditentukan berdasarkan probabilitas dari state saat ini

import random

random.seed(42)

# Daftar state yang bisa dialami NPC di Survival Game
states = ["PATROL", "SCAVENGE", "ATTACK", "RETREAT"]

# Matriks probabilitas transisi antar state (jumlah tiap baris = 1.00)
transition = {
    "PATROL":   [0.45, 0.25, 0.25, 0.05],
    "SCAVENGE": [0.30, 0.40, 0.15, 0.15],
    "ATTACK":   [0.15, 0.10, 0.60, 0.15],
    "RETREAT":  [0.40, 0.25, 0.05, 0.30]
}


def next_state(current_state):
    # Memilih state berikutnya secara acak sesuai bobot probabilitas transisi
    return random.choices(
        states,
        weights=transition[current_state],
        k=1
    )[0]


# Simulasi perubahan state NPC selama 10 langkah
state = "PATROL"

for t in range(10):
    state = next_state(state)
    print(f"Step {t + 1}: {state}")

print()

# Perhitungan distribusi probabilitas 5 langkah ke depan tanpa library eksternal (pengganti numpy)
P = [transition[s] for s in states]
distribution = [1.0, 0.0, 0.0, 0.0]  # State awal 100% di PATROL

for step in range(1, 6):
    new_dist = [0.0, 0.0, 0.0, 0.0]
    # Perkalian vektor distribusi dengan matriks transisi P
    for i in range(len(states)):
        for j in range(len(states)):
            new_dist[j] += distribution[i] * P[i][j]
    distribution = new_dist
    print(f"Step {step}: {[round(x, 4) for x in distribution]}")
