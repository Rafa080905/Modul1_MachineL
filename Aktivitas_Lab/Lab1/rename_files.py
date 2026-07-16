import os

def clean_rename(folder_path, prefix):
    files = os.listdir(folder_path)

    # ambil file gambar
    image_files = [f for f in files if f.endswith(('.jpg', '.png', '.jpeg'))]

    image_files.sort()

    # rename ke temporary dulu biar gak bentrok
    for i, file in enumerate(image_files):
        old_path = os.path.join(folder_path, file)
        temp_path = os.path.join(folder_path, f"temp_{i}.jpg")
        os.rename(old_path, temp_path)

    # rename final
    temp_files = os.listdir(folder_path)
    temp_files = [f for f in temp_files if f.startswith("temp_")]
    temp_files.sort()

    for i, file in enumerate(temp_files, start=1):
        old_path = os.path.join(folder_path, file)
        new_path = os.path.join(folder_path, f"{prefix}{i}.jpg")
        os.rename(old_path, new_path)

    print(f"Clean rename done in {folder_path}")

# jalankan
clean_rename("data/dataset_custom/botol", "botol")
clean_rename("data/dataset_custom/gelas", "gelas")
clean_rename("data/dataset_custom/piring", "piring")