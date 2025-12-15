import pandas as pd
import random

data = []

for _ in range(1000):
    screen_time = round(random.uniform(2, 10), 1)
    screen_malam = round(random.uniform(0, 5), 1)
    notif_malam = random.randint(0, 30)
    jam_tidur = random.randint(21, 3) if random.random() > 0.5 else random.randint(0, 5)
    cek_hp = random.randint(0, 15)

    # Logika label (simulasi cerdas)
    if screen_malam > 3 or notif_malam > 15 or cek_hp > 8:
        label = "Buruk"
    elif screen_malam > 1.5 or notif_malam > 5:
        label = "Cukup"
    else:
        label = "Baik"

    data.append([
        screen_time,
        screen_malam,
        notif_malam,
        jam_tidur,
        cek_hp,
        label
    ])

df = pd.DataFrame(data, columns=[
    "screen_time",
    "screen_malam",
    "notif_malam",
    "jam_tidur",
    "cek_hp",
    "label"
])

df.to_csv("data/sleep_dataset.csv", index=False)
print("✅ Dataset 1000 data berhasil dibuat!")
