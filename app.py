import os
import json
from urllib.request import Request, urlopen
from urllib.error import HTTPError, URLError

from copy import deepcopy

from flask import Flask, jsonify, render_template, request, send_file

from demo_data import DOCTORS, LABS, MEDICINES, PHARMACIES, RECORDS

app = Flask(__name__)
booked_slots = set()
demo_lab_bookings = []
demo_orders = []
LAB_DEMO_TEST_TYPES = {"MRI Scan", "X-Ray", "CT Scan", "Ultrasound", "Blood Test", "Pathology Test"}
LAB_DEMO_SLOTS = {"Today": {"10:30 AM", "1:00 PM"}, "Tomorrow": {"9:00 AM", "12:00 PM"}}
clinic_distance_cache = None
DISTANCE_ORIGIN = "Guru Nanak Dev Engineering College, Mailoor Road, Bidar, Karnataka 585403, India"


@app.get("/")
def home():
    return render_template("index.html", google_maps_api_key=os.getenv("GOOGLE_MAPS_API_KEY", ""))


@app.get("/api/demo-data")
def demo_data():
    doctors = deepcopy(DOCTORS)
    for doctor in doctors:
        doctor["slots"] = [
            {"id": f"{doctor['id']}-{index}", "label": label}
            for index, label in enumerate(doctor["slots"])
            if f"{doctor['id']}-{index}" not in booked_slots
        ]
    return jsonify({
        "sampleLocation": "MG Road, Bengaluru (sample patient location)",
        "doctors": doctors,
        "labs": deepcopy(LABS),
        "pharmacies": deepcopy(PHARMACIES),
        "medicines": deepcopy(MEDICINES),
        "records": deepcopy(RECORDS),
        "labBookings": deepcopy(demo_lab_bookings),
        "orders": deepcopy(demo_orders),
    })


@app.get("/api/doctor-distances")
def doctor_distances():
    """Return Google driving distances from GNDEC to each listed clinic."""
    global clinic_distance_cache
    api_key = os.getenv("GOOGLE_MAPS_API_KEY", "").strip()
    if not api_key:
        return jsonify({"enabled": False, "message": "Google Routes API key is not configured."})
    if clinic_distance_cache is not None:
        return jsonify({"enabled": True, "origin": "Guru Nanak Dev Engineering College, Bidar", "distances": clinic_distance_cache})

    locations = {}
    for doctor in DOCTORS:
        clinic = doctor.get("clinic", "").strip()
        address = doctor.get("address", "").strip()
        vague_clinics = ("listed in bidar", "practice in bidar")
        if not clinic or any(item in clinic.lower() for item in vague_clinics):
            continue
        if address.lower() in {"bidar", "bidar, karnataka"} and clinic.lower() in {"clinic", "practice in bidar"}:
            continue
        location_key = f"{clinic}|{address}"
        locations.setdefault(location_key, {"clinic": clinic, "address": address})

    location_list = list(locations.items())
    results_by_location = {}
    # The Routes API allows up to 50 address-based waypoints per request; one is the origin.
    for start in range(0, len(location_list), 49):
        batch = location_list[start:start + 49]
        request_body = {
            "origins": [{"waypoint": {"address": DISTANCE_ORIGIN}}],
            "destinations": [
                {"waypoint": {"address": f"{item['clinic']}, {item['address']}, Karnataka, India"}}
                for _, item in batch
            ],
            "travelMode": "DRIVE",
            "routingPreference": "TRAFFIC_UNAWARE",
            "units": "METRIC",
        }
        req = Request(
            "https://routes.googleapis.com/distanceMatrix/v2:computeRouteMatrix",
            data=json.dumps(request_body).encode("utf-8"),
            headers={
                "Content-Type": "application/json",
                "X-Goog-Api-Key": api_key,
                "X-Goog-FieldMask": "originIndex,destinationIndex,status,condition,distanceMeters",
            },
            method="POST",
        )
        try:
            with urlopen(req, timeout=20) as response:
                matrix = json.loads(response.read().decode("utf-8"))
        except (HTTPError, URLError, TimeoutError, json.JSONDecodeError):
            return jsonify({"enabled": False, "message": "Google Routes could not calculate clinic distances. Check the API key and Routes API setup."}), 502
        for element in matrix:
            index = element.get("destinationIndex")
            if index is None or element.get("condition") != "ROUTE_EXISTS" or "distanceMeters" not in element:
                continue
            key = batch[index][0]
            results_by_location[key] = round(element["distanceMeters"] / 1000, 1)

    clinic_distance_cache = {
        doctor["id"]: results_by_location[f"{doctor.get('clinic', '').strip()}|{doctor.get('address', '').strip()}"]
        for doctor in DOCTORS
        if f"{doctor.get('clinic', '').strip()}|{doctor.get('address', '').strip()}" in results_by_location
    }
    return jsonify({"enabled": True, "origin": "Guru Nanak Dev Engineering College, Bidar", "distances": clinic_distance_cache})


@app.post("/api/demo-appointments")
def book_demo_appointment():
    payload = request.get_json(silent=True) or {}
    doctor = next((item for item in DOCTORS if item["id"] == payload.get("doctorId")), None)
    slot_id = payload.get("slotId", "")
    valid_slots = {f"{doctor['id']}-{index}" for index in range(len(doctor["slots"]))} if doctor else set()
    if not doctor or slot_id not in valid_slots:
        return jsonify({"error": "Choose a valid demo doctor and appointment slot."}), 400
    if slot_id in booked_slots:
        return jsonify({"error": "That demo slot has already been booked. Please choose another."}), 409
    booked_slots.add(slot_id)
    return jsonify({"message": f"Demo appointment booked with {doctor['name']} for {doctor['slots'][int(slot_id.rsplit('-', 1)[1])]}.", "demoOnly": True}), 201


@app.post("/api/demo-lab-bookings")
def book_demo_lab():
    payload = request.get_json(silent=True) or {}
    lab = next((item for item in LABS if item["id"] == payload.get("labId")), None)
    test_type = payload.get("testType")
    date = payload.get("date")
    time = payload.get("time")
    if not lab or test_type not in LAB_DEMO_TEST_TYPES or date not in LAB_DEMO_SLOTS or time not in LAB_DEMO_SLOTS[date]:
        return jsonify({"error": "Choose a valid demo lab, test, date, and time."}), 400
    if any(item["labId"] == lab["id"] and item["date"] == date and item["time"] == time for item in demo_lab_bookings):
        return jsonify({"error": "That sample lab time was just selected. Please choose another."}), 409
    booking = {
        "labId": lab["id"], "lab": lab["name"], "testType": test_type,
        "date": date, "time": time, "address": lab["address"], "demoOnly": True,
    }
    demo_lab_bookings.append(booking)
    return jsonify({"message": f"Demo {test_type} slot recorded at {lab['name']} for {date}, {time}.", "booking": booking, "demoOnly": True}), 201


@app.post("/api/demo-orders")
def place_demo_order():
    payload = request.get_json(silent=True) or {}
    medicine = next((item for item in MEDICINES if item["id"] == payload.get("medicineId")), None)
    if not medicine:
        return jsonify({"error": "Choose a valid demo product."}), 400
    order = {"product": medicine["name"], "price": medicine["price"], "store": next(store["name"] for store in PHARMACIES if store["id"] == medicine["storeId"]), "demoOnly": True}
    demo_orders.append(order)
    return jsonify({"message": f"Demo order placed for {medicine['name']}. No payment or delivery was created.", "order": order}), 201


@app.get("/api/demo-records/<record_id>/download")
def download_demo_record(record_id):
    record = next((item for item in RECORDS if item["id"] == record_id), None)
    if record is None:
        return jsonify({"error": "Demo record not found."}), 404
    file_path = os.path.join(app.static_folder, "records", record["assetPath"])
    return send_file(
        file_path,
        mimetype="image/png" if record["format"] == "PNG image" else "application/pdf",
        as_attachment=request.args.get("download") == "1",
        download_name=os.path.basename(file_path),
        conditional=True,
    )


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=int(os.getenv("PORT", "5000")),
        debug=os.getenv("FLASK_DEBUG", "0") == "1",
    )
