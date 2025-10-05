from PIL import Image, ImageDraw, ImageFont
from fpdf import FPDF
import qrcode
import os

def generate_qr_code(data, output_path):
    qr = qrcode.QRCode(version=1, box_size=10, border=5)
    qr.add_data(data)
    qr.make(fit=True)
    img = qr.make_image(fill='black', back_color='white')
    img.save(output_path)

def generate_card_image_and_pdf(name, address, age, gender, qualification, photo_path, card_output_path, pdf_output_path, template_id):
    card_width, card_height = (1000, 600)
    background = Image.new('RGB', (card_width, card_height), color='white')
    draw = ImageDraw.Draw(background)

    try:
        font_large = ImageFont.truetype("arial.ttf", 40)
        font_small = ImageFont.truetype("arial.ttf", 30)
    except:
        font_large = ImageFont.load_default()
        font_small = ImageFont.load_default()

    # Paste the user photo
    photo = Image.open(photo_path).resize((200, 200))
    background.paste(photo, (50, 50))

    # Add text information
    draw.text((300, 50), f"Name: {name}", fill="black", font=font_large)
    draw.text((300, 110), f"Age: {age}", fill="black", font=font_small)
    draw.text((300, 160), f"Gender: {gender}", fill="black", font=font_small)
    draw.text((300, 210), f"Qualification: {qualification}", fill="black", font=font_small)
    draw.text((300, 260), f"Address: {address}", fill="black", font=font_small)

    # Save JPG
    background.save(card_output_path)

    # Create PDF
    pdf = FPDF()
    pdf.add_page()
    pdf.image(card_output_path, x=10, y=10, w=180)
    pdf.output(pdf_output_path)
