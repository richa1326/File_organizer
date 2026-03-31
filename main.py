import os
import shutil # Used to move files 

#Folder to organise
SOURCE_FOLDER = "sample_files"

# File type categories
FILE_TYPES = {
    "Images": [".jpg", ".png", ".jpeg"],
    "Documents": [".pdf", ".txt", ".docx"],
    "Videos": [".mp4", ".mkv"],
    "Music": [".mp3"],
    "Code": [".py", ".java", ".cpp"]
}

def create_folders():
    for folder in FILE_TYPES:
        path = os.path.join(SOURCE_FOLDER , folder)
        if not os.path.exists(path):
            os.makedirs(path)
            
def get_category(filename):
    ext = os.path.splitext(filename)[1].lower()

    for category , extensions in FILE_TYPES.items():
        if ext in extensions:
            return category
        

    return 'others'

def organise_files():
    for file in os.listdir(SOURCE_FOLDER):
        file_path = os.path.join(SOURCE_FOLDER , file)

        if os.path.isfile(file_path):
            category = get_category(file)

            destination_folder = os.path.join(SOURCE_FOLDER, category)

            if not os.path.exists(destination_folder):
                os.makedir(destination_folder)

            shutil.move(file_path , os.path.join(destination_folder , file))


            print(f"Moved {file} → {category}")



if __name__ == "__main__":
    create_folders()
    organise_files()
    print("\nFiles organized successfully!")