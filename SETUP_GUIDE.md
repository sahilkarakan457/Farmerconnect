# FarmerConnect - clean setup and feature configuration

## 1. Fresh data reset
This package intentionally contains **no old SQLite database and no old uploaded sample images**. This gives you a clean start. After migration, create a new admin and register new test accounts. Do not copy the old `db.sqlite3` or old `media` folder into this package if you want the reset to remain complete.

## 2. Install and run (Windows PowerShell)
```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
Copy-Item .env.example .env
python manage.py makemigrations
python manage.py migrate
python manage.py createsuperuser
python manage.py check
python manage.py runserver
```
Open http://127.0.0.1:8000/.

## 3. Google and Facebook login
Social-login buttons are present and wired through django-allauth. They require provider OAuth credentials; buttons cannot authenticate users without them.

### Google
1. Create an OAuth 2.0 Web application in Google Cloud Console and enable the Google identity / OAuth consent setup.
2. Add this authorised redirect URI: `http://127.0.0.1:8000/accounts/social/google/login/callback/`
3. Put the client ID and secret in `.env` as `GOOGLE_CLIENT_ID` and `GOOGLE_CLIENT_SECRET`.

### Facebook
1. Create a Facebook app in Meta for Developers and add Facebook Login.
2. Add this valid OAuth redirect URI: `http://127.0.0.1:8000/accounts/social/facebook/login/callback/`
3. Put the app ID and app secret in `.env` as `FACEBOOK_CLIENT_ID` and `FACEBOOK_CLIENT_SECRET`.

Restart the server after editing `.env`. For production, use your HTTPS domain as the redirect URI and configure the provider app for production. Never commit `.env` or share secrets.

## 4. Product measurement
Farmers now choose a measurement unit for every listing (kg, quintal, tonne, gram, litre, dozen, piece, bag or box). The unit is displayed beside stock and per-unit price. Supplier listings already have their own unit field.

## 5. What needs external credentials
- Google/Facebook: OAuth client ID and secret from the provider.
- Razorpay: test key ID and secret; live payments only after business onboarding and live-key approval.
- OpenAI: API key for hosted AI responses; without it the built-in crop guidance remains available.
- Weather: Open-Meteo public forecast endpoint requires internet access; no API key is needed.

## 6. Important safety
Crop guidance is informational, not a diagnosis or pesticide prescription. Confirm field problems with a local agriculture officer / KVK. Test Razorpay in test mode before any real transaction.
