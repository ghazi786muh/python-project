import os
from PIL import Image, ImageFilter
from models.tool import Tool
class ImageFilters(Tool):
    def __init__(self):
        super().__init__("Image Filters")

    def apply_filters(self):
        image_path = input("Enter the path of the image you want to apply filters to: ")
        if not os.path.isfile(image_path):
            print("Invalid image path. Please try again.")
            return
        try:
            print("Filter options:")
            print("1. Blur")
            print("2. Sharpen")
            print("3. Edge Enhance")
            print("4. Grayscale")
            filter_choice = input("Enter your choice (1-4): ")
            image = Image.open(image_path)
            if filter_choice == '1':
                filtered_image = image.filter(ImageFilter.BLUR)
                filter_name = "blurred"
            elif filter_choice == '2':
                filtered_image = image.filter(ImageFilter.SHARPEN)
                filter_name = "sharpened"
            elif filter_choice == '3':
                filtered_image = image.filter(ImageFilter.EDGE_ENHANCE)
                filter_name = "edge_enhanced"
            elif filter_choice == '4':
                filtered_image = image.convert("L")
                filter_name = "grayscale"
            else:
                print("Invalid choice. Please try again.")
                return
            image_name = os.path.splitext(os.path.basename(image_path))[0]
            output_path = f"output/{image_name}_{filter_name}.jpg"
            filtered_image.save(output_path)
            print(f"Filtered image saved to {output_path}")
        except Exception as e:
            print(f"An error occurred: {e}")
