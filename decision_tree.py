# Decision Tree untuk NPC Survival Game
# Algoritma mengecek kondisi dari root sampai ketemu Action Node yang sesuai


class Action:
    # Node daun yang langsung mengembalikan aksi akhir NPC
    def __init__(self, action):
        self.action = action

    def make_decision(self, state):
        return self.action


class Decision:
    # Node percabangan: jika kondisi True ke true_node, jika False ke false_node
    def __init__(self, condition, true_node, false_node):
        self.condition = condition
        self.true_node = true_node
        self.false_node = false_node

    def make_decision(self, state):
        if self.condition(state):
            return self.true_node.make_decision(state)

        return self.false_node.make_decision(state)


# Action Nodes (daftar aksi yang bisa dilakukan NPC)
attack = Action("ATTACK")
retreat = Action("RETREAT")
reload_ammo = Action("RELOAD")
heal = Action("HEAL")
scavenge = Action("SCAVENGE")
patrol = Action("PATROL")

# Decision Nodes (disusun dari cabang paling bawah ke root)

# Kalau musuh dekat, cek apakah amunisi masih ada
ammo_decision = Decision(
    lambda s: s["ammo"] > 0,
    attack,
    reload_ammo
)

# Kalau musuh jauh, cek apakah NPC lapar (butuh cari sumber daya)
hunger_decision = Decision(
    lambda s: s["hunger"] > 60,
    scavenge,
    patrol
)

# Cek jarak musuh: < 10 meter masuk mode tempur, >= 10 meter cek kebutuhan survival
distance_decision = Decision(
    lambda s: s["distance"] < 10,
    ammo_decision,
    hunger_decision
)

# Kalau HP rendah, cek punya medkit atau tidak
medkit_decision = Decision(
    lambda s: s["medkit"] > 0,
    heal,
    retreat
)

# Root: prioritas utama cek HP dulu untuk bertahan hidup
root = Decision(
    lambda s: s["hp"] < 30,
    medkit_decision,
    distance_decision
)

# Simulasi kondisi NPC Survival Game
daftar_state = [
    {"hp": 25, "medkit": 1, "ammo": 10, "distance": 6, "hunger": 30},   # HP kritis, ada medkit -> HEAL
    {"hp": 20, "medkit": 0, "ammo": 10, "distance": 6, "hunger": 30},   # HP kritis, medkit habis -> RETREAT
    {"hp": 70, "medkit": 1, "ammo": 15, "distance": 5, "hunger": 20},   # Musuh dekat, ada ammo -> ATTACK
    {"hp": 70, "medkit": 1, "ammo": 0, "distance": 5, "hunger": 20},    # Musuh dekat, ammo habis -> RELOAD
    {"hp": 80, "medkit": 1, "ammo": 10, "distance": 15, "hunger": 75},  # Aman tapi lapar -> SCAVENGE
    {"hp": 80, "medkit": 1, "ammo": 10, "distance": 15, "hunger": 25},  # Semua aman -> PATROL
]

for i, state in enumerate(daftar_state, 1):
    print(f"Kondisi {i}: {state}")
    print("Decision:", root.make_decision(state))
