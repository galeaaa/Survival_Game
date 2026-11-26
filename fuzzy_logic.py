# Fuzzy Logic untuk NPC Survival Game
# Keputusan diambil dari derajat keanggotaan (nilai 0.0 sampai 1.0)


def clamp(value):
    # Membatasi nilai keanggotaan agar tetap di rentang 0.0 - 1.0
    return max(0.0, min(1.0, value))


# Membership function untuk HP (0 - 100)
def low_health(hp):
    return clamp((50 - hp) / 30)


def medium_health(hp):
    return max(0.0, 1 - abs(hp - 50) / 30)


def high_health(hp):
    return clamp((hp - 50) / 30)


# Membership function untuk jarak musuh
def enemy_near(distance):
    return clamp((10 - distance) / 8)


def enemy_far(distance):
    return 1.0 - enemy_near(distance)


# Membership function untuk tingkat kelaparan (0 - 100)
def high_hunger(hunger):
    return clamp((hunger - 40) / 40)


def fuzzy_decision(hp, distance, hunger):
    # Hitung derajat keanggotaan masing-masing kondisi
    low = low_health(hp)
    medium = medium_health(hp)
    high = high_health(hp)
    near = enemy_near(distance)
    far = enemy_far(distance)
    hungry = high_hunger(hunger)

    # Aturan fuzzy (operator AND menggunakan fungsi min)
    scores = {
        "RETREAT": min(low, near),       # HP rendah dan musuh dekat
        "DEFEND": min(medium, near),     # HP sedang dan musuh dekat
        "ATTACK": min(high, near),       # HP tinggi dan musuh dekat
        "SCAVENGE": min(hungry, far)     # Lapar dan musuh jauh
    }

    # Jika semua skor aturan bernilai 0, NPC patroli saja
    if max(scores.values()) == 0:
        return "PATROL", scores

    # Prioritas ketika terjadi nilai yang sama (tie-breaker)
    priority = {
        "RETREAT": 4,
        "DEFEND": 3,
        "SCAVENGE": 2,
        "ATTACK": 1
    }

    # Pilih aksi dengan skor tertinggi (jika seri, pilih prioritas tertinggi)
    action = max(
        scores,
        key=lambda a: (scores[a], priority[a])
    )

    return action, scores


# Contoh pengujian berbagai kondisi NPC
daftar_kondisi = [
    (35, 4, 20),    # Nilai RETREAT dan DEFEND seri (0.5), menang RETREAT karena prioritas
    (80, 3, 20),    # HP tinggi dan musuh dekat -> ATTACK
    (75, 12, 80),   # Lapar dan musuh jauh -> SCAVENGE
    (90, 15, 20),   # Semua skor 0 -> PATROL
]

for hp, distance, hunger in daftar_kondisi:
    action, scores = fuzzy_decision(hp, distance, hunger)
    print(f"HP={hp}, Distance={distance}, Hunger={hunger}")
    print("Fuzzy scores:", scores)
    print("Decision:", action)
    print()
