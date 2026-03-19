from flask import Flask, render_template, send_file, url_for
import qrcode
import io
import os

app = Flask(__name__)
UPI_VPA = os.environ.get('UPI_VPA', '9901602603@upi')  # default; override via Render env var
MERCHANT_NAME = os.environ.get('MERCHANT_NAME', 'Shakti AI')
PHONE = os.environ.get('PHONE', '9901602603')

def create_upi_uri(vpa, name, amount=None, txn_note=None):
    params = f"pa={vpa}&pn={name}"
    if amount:
        params += f"&am={amount}"
    if txn_note:
        params += f"&tn={txn_note}"
    return f"upi://pay?{params}"

@app.route('/')
def index():
    return render_template('index.html', phone=PHONE)

@app.route('/pay')
def pay():
    upi_vpa = UPI_VPA
    upi_uri = create_upi_uri(upi_vpa, MERCHANT_NAME)
    gpay_intent = f"https://pay.google.com/gp/p/ui/pay?pa={upi_vpa}&pn={MERCHANT_NAME}"
    wa_link = f"https://wa.me/{PHONE}?text=Hello%20Shakti%20AI"
    return render_template('pay.html', upi_vpa=upi_vpa, upi_uri=upi_uri, gpay_intent=gpay_intent, wa_link=wa_link)

@app.route('/qr')
def qr():
    upi_vpa = UPI_VPA
    upi_uri = create_upi_uri(upi_vpa, MERCHANT_NAME)
    img = qrcode.make(upi_uri)
    buf = io.BytesIO()
    img.save(buf, format='PNG')
    buf.seek(0)
    return send_file(buf, mimetype='image/png')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=int(os.environ.get('PORT', 5000)), debug=False)
