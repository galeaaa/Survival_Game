# Behaviour Tree untuk NPC Survival Game
# Setiap node mengembalikan status: SUCCESS, FAILURE, atau RUNNING

SUCCESS = "SUCCESS"
FAILURE = "FAILURE"
RUNNING = "RUNNING"


class Condition:
    # Mengecek syarat tertentu pada state NPC
    def __init__(self, check):
        self.check = check

    def run(self, state):
        if self.check(state):
            return SUCCESS
        return FAILURE


class Action:
    # Menjalankan aksi NPC (bisa langsung selesai/SUCCESS atau berjalan terus/RUNNING)
    def __init__(self, name, status=SUCCESS):
        self.name = name
        self.status = status

    def run(self, state):
        state["action"] = self.name
        return self.status


class Sequence:
    # Menjalankan semua child berurutan; berhenti jika ada yang FAILURE atau RUNNING
    def __init__(self, children):
        self.children = children

    def run(self, state):
        for child in self.children:
            result = child.run(state)
            if result != SUCCESS:
                return result
        return SUCCESS


class Selector:
    # Memilih alternatif dari kiri ke kanan; berhenti jika ada yang SUCCESS atau RUNNING
    def __init__(self, children):
        self.children = children

    def run(self, state):
        for child in self.children:
            result = child.run(state)
            if result != FAILURE:
                return result
        return FAILURE


# Cabang bertahan hidup: cek HP rendah lalu pakai medkit atau mundur
heal_sequence = Sequence([
    Condition(lambda s: s["hp"] < 30),
    Condition(lambda s: s["medkit"] > 0),
    Action("HEAL")
])

retreat_sequence = Sequence([
    Condition(lambda s: s["hp"] < 30),
    Action("RETREAT")
])

# Cabang menghadapi musuh: jika jarak < 10, serang kalau ada peluru atau reload
attack_sequence = Sequence([
    Condition(lambda s: s["distance"] < 10),
    Condition(lambda s: s["ammo"] > 0),
    Action("ATTACK")
])

reload_sequence = Sequence([
    Condition(lambda s: s["distance"] < 10),
    Action("RELOAD", RUNNING)
])

# Cabang mengelola sumber daya: cari logistik jika lapar > 60
scavenge_sequence = Sequence([
    Condition(lambda s: s["hunger"] > 60),
    Action("SCAVENGE", RUNNING)
])

# Root Behaviour Tree: pilih perilaku dari prioritas tertinggi ke terendah
root = Selector([
    heal_sequence,
    retreat_sequence,
    attack_sequence,
    reload_sequence,
    scavenge_sequence,
    Action("PATROL", RUNNING)  # Default jika tidak ada ancaman atau kebutuhan mendesak
])

# Simulasi kondisi NPC Survival Game
daftar_state = [
    {"hp": 25, "medkit": 1, "ammo": 8, "distance": 5, "hunger": 20},   # HEAL
    {"hp": 15, "medkit": 0, "ammo": 8, "distance": 5, "hunger": 20},   # RETREAT
    {"hp": 75, "medkit": 1, "ammo": 10, "distance": 6, "hunger": 30},  # ATTACK
    {"hp": 75, "medkit": 1, "ammo": 0, "distance": 6, "hunger": 30},   # RELOAD (RUNNING)
    {"hp": 80, "medkit": 1, "ammo": 10, "distance": 20, "hunger": 75}, # SCAVENGE (RUNNING)
    {"hp": 90, "medkit": 1, "ammo": 10, "distance": 20, "hunger": 25}, # PATROL (RUNNING)
]

for i, state in enumerate(daftar_state, 1):
    status = root.run(state)
    print(f"Kondisi {i}: {state['action']} (Status: {status})")
