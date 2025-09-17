import qrcode
from PIL import Image
import os

def generate_qr_with_logo():
    url = input("Enter the website URL to generate QR code: ").strip()
    if not url:
        print("URL cannot be empty.")
        return

    # Generate QR code
    qr = qrcode.QRCode(
        version=3,  # increased version for better capacity/error correction
        error_correction=qrcode.constants.ERROR_CORRECT_H,  # High error correction for logo overlay
        box_size=10,
        border=4,
    )
    qr.add_data(url)
    qr.make(fit=True)

    qr_img = qr.make_image(fill='black', back_color='white').convert('RGB')

    # Resize QR code to 5cm x 5cm at 300 dpi
    dpi = 300
    size_cm = 5
    size_px = int((size_cm / 2.54) * dpi)
    qr_img = qr_img.resize((size_px, size_px), Image.Resampling.LANCZOS)

    # Load the logo image
    logo_path = input("Enter the path to your logo image file (PNG preferred): ").strip()
    if not os.path.isfile(logo_path):
        print("Logo file not found. Please check the path.")
        return

    logo = Image.open(logo_path)

    # Calculate logo size (e.g. 20% of the QR code)
    logo_size = int(size_px * 0.20)
    logo = logo.resize((logo_size, logo_size), Image.Resampling.LANCZOS)

    # Calculate position to paste the logo (centered)
    pos = ((qr_img.size[0] - logo_size) // 2, (qr_img.size[1] - logo_size) // 2)

    # Paste the logo onto the QR code (with transparency support)
    qr_img.paste(logo, pos, mask=logo if logo.mode == 'RGBA' else None)

    # Save final image
    save_path = os.path.join(os.getcwd(), "qrcode_with_logo.png")
    qr_img.save(save_path, dpi=(dpi, dpi))

    print(f"QR code with logo saved at: {save_path}")

if __name__ == "__main__":
    print("Program started. Please enter the website URL and logo path when prompted.")
    generate_qr_with_logo()
