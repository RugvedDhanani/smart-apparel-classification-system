import os
import shutil
import pandas as pd

csv_path = "dataset/styles.csv"
images_path = "dataset/images"
output_path = "dataset/filtered_v2"

target_categories = [
    "Tshirts",
    "Shirts",
    "Casual Shoes",
    "Sandals",
    "Heels",
    "Handbags",
    "Dresses"
]

os.makedirs(output_path, exist_ok=True)

for category in target_categories:
    folder = category.replace(" ", "_")
    os.makedirs(os.path.join(output_path, folder), exist_ok=True)

df = pd.read_csv(csv_path, on_bad_lines='skip')

count = {cat: 0 for cat in target_categories}
limit_per_class = 560

for _, row in df.iterrows():
    category = row.get("articleType")
    image_id = str(row.get("id")) + ".jpg"

    if category in target_categories and count[category] < limit_per_class:
        src = os.path.join(images_path, image_id)

        if os.path.exists(src):
            folder = category.replace(" ", "_")
            dst = os.path.join(output_path, folder, image_id)
            shutil.copy(src, dst)
            count[category] += 1

print("Done")
print(count)