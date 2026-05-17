import json
import random

brands = [
    "Samsung",
    "OnePlus",
    "iQOO",
    "Xiaomi",
    "Realme",
    "Vivo",
    "Oppo",
    "Motorola",
    "Nothing",
    "Poco"
]

processors = [
    "Snapdragon 8 Gen 3",
    "Snapdragon 8 Gen 2",
    "Dimensity 9200",
    "Dimensity 8300",
    "Snapdragon 7 Gen 3"
]

displays = [
    "AMOLED 120Hz",
    "AMOLED 144Hz",
    "Dynamic AMOLED",
    "OLED 120Hz",
    "FHD+ AMOLED"
]

ram_options = [
    "8GB",
    "12GB",
    "16GB"
]

storage_options = [
    "128GB",
    "256GB",
    "512GB"
]

battery_options = [
    "4500mAh",
    "5000mAh",
    "5500mAh",
    "6000mAh"
]

charging_options = [
    "45W",
    "67W",
    "80W",
    "100W",
    "120W"
]

camera_options = [
    "50MP",
    "64MP",
    "108MP",
    "200MP"
]

types = [
    "Gaming",
    "Camera",
    "Battery",
    "All Rounder"
]

mobiles = []

for i in range(1, 501):

    brand = random.choice(brands)

    mobile = {

        "name": f"{brand} Pro {i}",

        "price": random.randint(15000, 90000),

        "ram": random.choice(ram_options),

        "storage": random.choice(storage_options),

        "processor": random.choice(processors),

        "display": random.choice(displays),

        "battery": random.choice(battery_options),

        "charging": random.choice(charging_options),

        "camera": random.choice(camera_options),

        "type": random.choice(types),

        # BETTER IMAGE SOURCE
        "image": f"https://picsum.photos/seed/{brand}{i}/400/300"
    }

    mobiles.append(mobile)

with open("data/mobiles.json", "w") as file:

    json.dump(
        mobiles,
        file,
        indent=2
    )

print("500 AI mobile dataset generated successfully!")