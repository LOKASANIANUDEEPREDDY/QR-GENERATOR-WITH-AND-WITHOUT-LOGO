import qrcode
import os
import qrcode.image.svg

def generate_svg_qr():
    url = input("Enter the website URL to generate QR code (SVG): ").strip()
    if not url:
        print("URL cannot be empty.")
        return

    # Use the SVG image factory
    factory = qrcode.image.svg.SvgImage

    # Generate QR code image (SVG)
    qr_svg = qrcode.make(url, image_factory=factory)

    # Save SVG to current directory
    svg_path = os.path.join(os.getcwd(), "qrcode.svg")
    qr_svg.save(svg_path)

    print(f"QR code SVG saved at: {svg_path}")

if __name__ == "__main__":
    generate_svg_qr()
