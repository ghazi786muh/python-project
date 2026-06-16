import os
import shutil



from models.tool import Tool

class FileSorter(Tool):
    def __init__(self):
        super().__init__("File Sorter")

    def sort_files(self):
        folder_path = input("Enter the folder path to sort: ")
        if not os.path.exists(folder_path):
            print("Folder does not exist.")
            return
        files = os.listdir(folder_path)
        for file in files:
            #getting full path of file
            file_path = os.path.join(folder_path, file)
            if os.path.isdir(file_path):
                continue
            #Now Knowing the Extension ?
            file_extension = file.split(".")[-1].lower()
            print(f"Sorting file: {file} with extension: {file_extension}")
            if file_extension in ["jpg", "jpeg", "png", "gif"]:
                dest_folder = "Images"
            elif file_extension in ["mp4", "avi", "mkv"]:
                dest_folder = "Videos"
            elif file_extension in ["pdf", "docx", "txt", "xlsx", "pptx", "csv"]:
                dest_folder = "Documents"
            else:
                dest_folder = "Others"
            dest_folder_path = os.path.join(folder_path, dest_folder)
            if not os.path.exists(dest_folder_path):
                os.makedirs(dest_folder_path)
            shutil.move(file_path, os.path.join(dest_folder_path, file))
        print("Files sorted successfully!")

        