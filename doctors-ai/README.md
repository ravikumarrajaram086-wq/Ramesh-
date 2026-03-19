# Shakti AI (doctors-ai)

This service provides a small Flask app with UPI payment (Google Pay intent + QR) and WhatsApp contact.

Run locally:
- python3 -m venv venv && source venv/bin/activate
- pip install -r requirements.txt
- python main.py
- Open http://localhost:5000 and /pay

Docker:
- docker build -t shakti-ai ./doctors-ai
- docker run -p 5000:5000 shakti-ai

Render deployment:
- Root directory: `doctors-ai`
- Dockerfile present in doctors-ai/
- Set these environment variables in Render:
  - UPI_VPA = 9901602603@upi
  - MERCHANT_NAME = Shakti AI
  - PHONE = 9901602603
