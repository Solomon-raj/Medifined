# Medifined demo

A Flask prototype for nearby appointments, laboratory visits, sample health records, and pharmacy orders.

## Run locally

### Windows PowerShell

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python app.py
```

Open the local address printed by Flask. The app loads demo data automatically. Sample appointment bookings, lab bookings, and medicine orders are held in memory and reset when the Flask server restarts. The Prescriptions & Reports screen displays synthetic files; added prescription uploads stay in the current browser only. The lab screen uses the supplied Bidar directory PDF for listed facility names, addresses, hours, and phones, with unverified sample slot times. The medicine screen uses product names and example brands from the supplied OTC reference PDF; store inventory, prices, and orders are demo data only. No payment or real booking is performed.

## Open the app on an iQOO Z10 Lite

The interface is tuned for the phone's narrow portrait viewport. For a temporary link on the same Wi-Fi network:

1. Run `python app.py` on the computer and leave it running.
2. In PowerShell, run `ipconfig` and find the computer's IPv4 address.
3. On the phone, while connected to that same Wi-Fi, open `http://COMPUTER-IP:5000` (replace `COMPUTER-IP` with the address from `ipconfig`).

If Windows Firewall asks, allow Python on your private network. This local link works only while the computer and Flask app are on.

## Public mobile link with Render

The included `render.yaml` is ready for a Render Blueprint deploy. Push this project to GitHub, connect that repository in Render, then create a Blueprint from the repo. Render builds the Flask app with Gunicorn and provides a public `onrender.com` link to open on the phone. Public deployment requires a connected GitHub repository and Render account.

## Optional live Google Maps search

Set `GOOGLE_MAPS_API_KEY` to a browser key restricted to the Maps JavaScript API and your website origins, then restart Flask. Also enable the Places API (New) and configure billing and quotas in Google Cloud. Without a key, the app still runs with fictional sample providers and their demo slots. Google place listings do not provide actual doctor availability.

PowerShell:

```powershell
$env:GOOGLE_MAPS_API_KEY = "your-restricted-browser-key"
python app.py
```

## Demo safety

All names, providers, availability, prices, locations, and record contents in the demo are fictional. No payment, delivery, medical file upload, or real appointment booking is performed. Do not use real patient records with this prototype.
