from flask import Flask, render_template, request, redirect, url_for, send_from_directory
import os
from fpdf import FPDF
from PIL import Image
import qrcode

app = Flask(__name__)

# Folder to store generated files
GENERATED_FOLDER = 'static/generated'
os.makedirs(GENERATED_FOLDER, exist_ok=True)

# Route for home page
@app.route('/')
def home():
    return render_template('home.html')

# Route for template selection page
@app.route('/templates')
def templates_page():
    return render_template('templates_page.html')

# Route to handle the form submission
@app.route('/submit/<template_id>', methods=['POST'])
def submit_card(template_id):
    if request.method == 'POST':
        # Get form data
        name = request.form['name']
        email = request.form['email']
        phone = request.form['phone']
        address = request.form['address']
        age = request.form['age']
        gender = request.form['gender']
        qualification = request.form['qualification']
        photo = request.files['photo']

        # Save photo
        photo_path = os.path.join(GENERATED_FOLDER, f'{name}_photo.jpg')
        photo.save(photo_path)

        # Generate QR code
        qr = qrcode.QRCode(version=1, error_correction=qrcode.constants.ERROR_CORRECT_L, box_size=10, border=4)
        qr.add_data(f'Name: {name}\nEmail: {email}\nPhone: {phone}')
        qr.make(fit=True)
        qr_code_image = qr.make_image(fill='black', back_color='white')
        qr_code_image_path = os.path.join(GENERATED_FOLDER, f'{name}_qr.png')
        qr_code_image.save(qr_code_image_path)

        # Generate PDF (visiting card style)
        pdf = FPDF()
        pdf.add_page()
        pdf.set_font("Arial", size=12)

        # Set layout for visiting card
        pdf.image(photo_path, x=10, y=10, w=40)
        pdf.ln(50)
        pdf.cell(200, 10, txt=f"Name: {name}", ln=True)
        pdf.cell(200, 10, txt=f"Email: {email}", ln=True)
        pdf.cell(200, 10, txt=f"Phone: {phone}", ln=True)
        pdf.cell(200, 10, txt=f"Address: {address}", ln=True)
        pdf.cell(200, 10, txt=f"Age: {age}", ln=True)
        pdf.cell(200, 10, txt=f"Gender: {gender}", ln=True)
        pdf.cell(200, 10, txt=f"Qualification: {qualification}", ln=True)

        pdf_filename = f'{name}_visiting_card.pdf'
        pdf_path = os.path.join(GENERATED_FOLDER, pdf_filename)
        pdf.output(pdf_path)

        # Generate JPG (visiting card style)
        image = Image.open(photo_path)
        image = image.resize((400, 400))
        jpg_filename = f'{name}_visiting_card.jpg'
        jpg_path = os.path.join(GENERATED_FOLDER, jpg_filename)
        image.save(jpg_path)

        return render_template('result.html', 
                               pdf_filename=pdf_filename, 
                               jpg_filename=jpg_filename, 
                               qr_code_path=qr_code_image_path,
                               template_id=template_id)

# Route to download PDF or JPG
@app.route('/download/<filetype>/<filename>')
def download_file(filetype, filename):
    folder = 'static/generated'
    if filetype in ['pdf', 'jpg']:
        return send_from_directory(folder, filename, as_attachment=True)
    return "Invalid file type", 400

if __name__ == '__main__':
    app.run(debug=True)
