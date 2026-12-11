
import os
import shutil

folder_path = "Test_Files"

if not os.path.exists(folder_path):
    os.makedirs(folder_path)

for filename in os.listdir(folder_path):
    file_path = os.path.join(folder_path, filename)

    if os.path.isfile(file_path):
        extension = filename.split(".")[-1].lower()

        if "." not in filename:
            extension = "Others"

        destination = os.path.join(folder_path, extension.upper())

        if not os.path.exists(destination):
            os.makedirs(destination)

        shutil.move(file_path, os.path.join(destination, filename))

print("File organization completed successfully!")
