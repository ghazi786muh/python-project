import qrcode

from models.tool import Tool

class QRGenerator(Tool):
    def __init__(self):
        super().__init__("QR Generator")

    def generate_qr_code(self):
        text = input("Enter the text or URL to generate QR code: ")
        filename = input("Enter the filename to save the QR code (without extension): ")
        qrimage = qrcode.make(text)
        output_path = f"output/{filename}.png"
        qrimage.save(output_path)
        print(f"QR code generated and saved to {output_path}")
