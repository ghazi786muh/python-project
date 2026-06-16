import os
from PIL import Image


from models.tool import Tool
class ImageConverter(Tool):
    def __init__(self):
        super().__init__("Image Converter")

    def convert_image(self):
        image_path = input("Enter the path of the image to convert: ")
        if not os.path.exists(image_path):
            print("File does not exist. Please try again.")
            return
        try:
            img = Image.open(image_path)
            print("Select the format to convert to:")
            print("1. JPEG")
            print("2. PNG")
            print("3. BMP")
            format_choice = input("Enter your choice (1-3): ")
            if format_choice == '1':
                new_format = 'JPEG'
                extension = 'jpg'
            elif format_choice == '2':
                new_format = 'PNG'
                extension = 'png'
            elif format_choice == '3':
                new_format = 'BMP'
                extension = 'bmp'
            else:
                print("Invalid choice. Please try again.")
                return
           
            filename = os.path.splitext(
                os.path.basename(image_path)
            )[0]
            output_path = f"output/{filename}.{extension}"
            if new_format == "JPEG":
                img = img.convert("RGB")
            img.save(output_path, new_format)
            print(f"Image converted and saved as {output_path}")
        except Exception as e:
            print(f"An error occurred: {e}")
            
      