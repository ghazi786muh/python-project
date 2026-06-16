from models.user import User

from tools.filesorter import FileSorter
from tools.qrgenerator import QRGenerator
from tools.videodownloader import VideoDownloader
from tools.imagefilters import ImageFilters
from tools.imageconverter import ImageConverter

print("=============================")
print("Welcome to Python Tools!")
print("=============================")

name = input("Please enter your name: ")
user = User(name)

while True:
    print("\nPlease select a tool:")
    print("1. File Sorter")
    print("2. QR Code Generator")
    print("3. Video Downloader")
    print("4. Image Filters")
    print("5. Image Converter")
    print("6. Exit")

    choice = input("Enter your choice (1-6): ")

    if choice == '1':
        file_sorter = FileSorter()
        file_sorter.sort_files()
    elif choice == '2':
        qrgenerator = QRGenerator()
        qrgenerator.generate_qr_code()
    elif choice == '3':
        video_downloader = VideoDownloader()
        video_downloader.download_video()
    elif choice == '4':
        image_filters = ImageFilters()
        image_filters.apply_filters()
    elif choice == '5':
        image_converter = ImageConverter()
        image_converter.convert_image()
    elif choice == '6':
        print("Thank you for using Python Tools! Goodbye!")
        break
    else:
        print("Invalid choice. Please try again.")