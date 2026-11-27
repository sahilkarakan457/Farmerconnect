# FarmerConnect Premium Upgrade

This archive keeps the existing FarmerConnect Django project and adds supplier listings, crop guidance, weather forecasts, payment initiation, notifications, and a dedicated conversation interface.

## Requirements
- Python 3.9+
- Django 4.2.x
- Internet access for live weather lookup and optional hosted integrations

## Windows / VS Code setup
1. Extract the ZIP file.
2. Open the inner `FarmerConnect` folder in VS Code (the folder containing `manage.py`).
3. Open Terminal > New Terminal.
4. Create and activate a virtual environment (recommended):

   ```powershell
   py -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

5. Install packages:

   ```powershell
   python -m pip install --upgrade pip
   pip install -r requirements.txt
   ```

6. Create a local `.env` file by copying `.env.example`. Keep API secrets private. The project can run without optional AI and Razorpay credentials; crop advice uses built-in general guidance and online payment remains unavailable until configured.
7. Create database migrations and apply them:

   ```powershell
   python manage.py makemigrations suppliers farmhelp payments notifications
   python manage.py migrate
   ```

   This refreshed archive intentionally starts without the previous SQLite database or sample media. Migrations create a clean database; register new accounts after setup.
8. Create an administrator:

   ```powershell
   python manage.py createsuperuser
   ```

9. Start the server:

   ```powershell
   python manage.py runserver
   ```

10. Open http://127.0.0.1:8000/ and sign in. Admin: http://127.0.0.1:8000/admin/.

## Main features
- Farmer, Industry Owner and Agricultural Supplier account roles
- Existing produce marketplace, farmer product management and buyer purchase requests
- Supplier marketplace for seeds, fertilizers, tools, equipment and irrigation supplies
- Order-linked live WebSocket chat using Django Channels (development uses an in-memory channel layer)
- In-app notification inbox for purchase request and acceptance/rejection events
- Crop assistant with built-in general guidance; optional OpenAI API support
- Current conditions and five-day weather outlook using Open-Meteo public endpoints
- Cash-on-delivery selection and optional Razorpay checkout/signature verification
- Django admin registration for core models
- Responsive layout and English/Hindi/Marathi language-switch infrastructure

## API credentials and limitations
- `OPENAI_API_KEY`: optional. Without it, the assistant uses built-in rule-based guidance. AI output is informational and not a diagnosis.
- Weather: uses Open-Meteo geocoding and forecast endpoints; internet access is required. Forecasts are not agricultural advisories.
- `RAZORPAY_KEY_ID` and `RAZORPAY_KEY_SECRET`: optional. Configure Razorpay test credentials first. Never put production secrets in source code or share them. Verify your account's webhook and deployment requirements before accepting real payments.
- Translation switching is configured for English, Hindi and Marathi. Full translation of every existing screen requires translation strings/catalogues and `compilemessages`; the language selector alone does not translate arbitrary English text.
- Live chat requires the ASGI app (`config.asgi:application`). The included in-memory channel layer is for local development and single-process testing only. For a multi-worker production deployment, configure Redis and `channels_redis` as the channel layer, then run an ASGI server such as Daphne/Uvicorn.

## Security before public deployment
- Replace the development secret key; set `DJANGO_DEBUG=False` and a correct `DJANGO_ALLOWED_HOSTS`.
- Use HTTPS, secure cookies, a production database, proper email SMTP, backups and a production static/media storage service.
- Review privacy, payment, refund, tax, consumer-protection and local agricultural-input rules before launch.
- Keep credentials in environment variables, never in Git or the ZIP.

See `SETUP_GUIDE.md` for clean reset instructions, measurement units, and Google/Facebook OAuth setup.
