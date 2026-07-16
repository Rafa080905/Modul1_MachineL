import os
from PIL import Image
import imagehash

def remove_duplicates(folder):
    hashes = {}
    deleted = 0

    for filename in os.listdir(folder):
        path = os.path.join(folder, filename)

        try:
            img = Image.open(path)
            img_hash = imagehash.average_hash(img)

            if img_hash in hashes:
                os.remove(path)
                deleted += 1
            else:
                hashes[img_hash] = filename

        except:
            continue

    print(f"Deleted {deleted} duplicate images in {folder}")

# jalankan
remove_duplicates("data/dataset_custom/botol")
remove_duplicates("data/dataset_custom/gelas")
remove_duplicates("data/dataset_custom/piring")