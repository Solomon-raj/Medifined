"""Demo data. Doctor directory entries are transcribed from the supplied Bidar directory PDF.
Profile photos and appointment slots are illustrative demo content, not verified listings.
"""

_DEMO_SLOTS = ["Today · 10:30 AM", "Tomorrow · 12:00 PM"]

_BIDAR_DOCTORS = {
    "General Medicine": [
        ("shashank-kulkarni", "Dr. Shashank Kulkarni", "MBBS, DNB Medicine", "Vishwa Hospital", "Mohan Market, Bidar", None),
        ("sunil-kalyane", "Dr. Sunil Kalyane", "MBBS, DNB General Medicine", "Vishwa Hospital", "Bidar", None),
        ("sachin-c-gudage", "Dr. Sachin C Gudage", None, "Gudage Hospital", "Bidar Bazar, Bidar", "Approx. ₹300"),
        ("suryawanshi-ravikumar", "Dr. Suryawanshi Ravikumar", None, "Sai Poly Clinic", "G.N. Jhira, Bidar", "Approx. ₹500"),
        ("sushil-kasnale", "Dr. Sushil Kasnale", None, "Clinic", "G.N. Jhira, Bidar", "Approx. ₹100"),
        ("adarsh-v-b", "Dr. Adarsh V B", None, "Adarsh Hospital", "Gandhi Gunj, Bidar", "Approx. ₹150"),
        ("sachin-patil", "Dr. Sachin Patil", None, "Vijayshree Health Care", "G.N. Jhira, Bidar", "Approx. ₹300"),
        ("dhananjay-reddy", "Dr. Dhananjay Reddy", None, "Mahalakshmi Surgical & Maternity Nursing Home", "G.N. Jhira, Bidar", None),
        ("anilkumar-eklure", "Dr. Anilkumar Eklure", None, "Bhalke Hospital", "KEB Road, Adarsh Colony, Bidar", None),
        ("shivashankarappa-h", "Dr. Shivashankarappa H", "MBBS", "Shilpa Medical Clinic", "Udgir Road, Bidar", None),
    ],
    "Paediatrics": [
        ("s-r-koujalgi", "Dr. S R Koujalgi", "Professor & HOD, Paediatrics", "BRIMS Bidar", "Bidar", None),
        ("sanjiv-biradar", "Dr. Sanjiv Biradar", "Associate Professor, Paediatrics", "BRIMS Bidar", "Bidar", None),
        ("vrashali-kulkarni", "Dr. Vrashali Kulkarni", "MBBS, DNB Paediatrics", "Vishwa Hospital", "Adarsh Colony, Bidar", None),
        ("c-anand-rao", "Dr. C. Anand Rao", "MBBS, DCH", "Swati Children's Clinic", "Basavanagar, Bidar", None),
        ("chandrashekar-angadi", "Dr. Chandrashekar Angadi", "MBBS, MD Paediatrics", "Practice in Bidar", "Bidar", "Approx. ₹150"),
        ("ramesh-othy", "Dr. Ramesh Othy", "MBBS, DCH", "Parvati Mother and Child Care Centre", "Bidar", None),
        ("nageshwar-narayan-rao", "Dr. Nageshwar Narayan Rao", None, "Dr. Nageshwar Narayan Rao Clinic", "Bidar", "Approx. ₹300"),
        ("c-s-malipatil", "Dr. C. S. Malipatil", None, "Ankur Children's Hospital", "Bidar", None),
        ("swami-mallikarjun", "Dr. Swami Mallikarjun", None, "Shivshankar Clinic", "Shivnagar North, Bidar", None),
        ("ravikant-pediatrics", "Dr. Ravikant", "Associate Professor, Paediatrics", "BRIMS Bidar", "Bidar", None),
    ],
    "Emergency / critical care": [
        ("ajay-patil", "Dr. Ajay Patil", "MBBS, MD Anaesthesia", "Vishwa Hospital · Critical Care & Anaesthesiology", "Bidar", None),
    ],
    "Dermatology": [
        ("vinaykumar-biyani", "Dr. Vinaykumar Biyani", "MBBS, MD Dermatology", "Biyani Skin and Hair Clinic", "Basweshwar Circle, Nandi Colony, Bidar", None),
        ("maheshwari-r-s", "Dr. Maheshwari R S", "Dermatologist", "Specialist Clinic - Skin And Bone Care", "Gandhi Gunj, Bidar", None),
        ("rajshekhar-kulkarni", "Dr. Rajshekhar Kulkarni", "Dermatologist", "Rajshekhar Kulkarni Skin & VD Clinic", "Udgir Road, Nawadgeri, Bidar", None),
        ("shivani-s-talpallikar", "Dr. Shivani S Talpallikar", "Cosmetologist & Skin Care", "Sanjeevani Clinic", "Gandhi Gunj, Bidar", None),
        ("mohammed-atik-ahmed", "Dr. Mohammed Atik Ahmed", "Dermatologist", "Listed in Bidar", "Bidar, Karnataka", None),
    ],
    "Ophthalmology": [
        ("shailesh-dabke", "Dr. Shailesh Dabke", None, "Dr. Dabke's Infinity Vision Eyecare Hospital", "Rang Mandir Road, Bank Colony, Bidar", None),
        ("mallikarjun-chatnalli", "Dr. Mallikarjun Chatnalli", None, "Basavajyoti Netralaya", "Mohan Market Road, Nandi Colony, Bidar", None),
        ("ballurkar-vijaykumar", "Dr. Ballurkar Vijaykumar S Kishanrao", "MBBS, MS Ophthalmology", "Venkatesh Eye Disease Clinic", "Station Road, Bidar", None),
        ("deepak-megur", "Dr. Deepak Megur", "MBBS, DOMS, FRCS", "Megur Eye Care Centre", "Bidar", None),
        ("bharathi-megur", "Dr. Bharathi Megur", "MBBS, DOMS", "Megur Eye Care Centre · Retina & Uvea Services", "Bidar", None),
        ("sybil", "Dr. Sybil", "MBBS, DOMS", "Dr. Salins Eye Hospital (Velemegna)", "Golekhana, Old City, Bidar", None),
        ("jyoti-marotirao-chavan", "Dr. Jyoti Marotirao Chavan", "MBBS, DO, DNB", "Dr. Salins Eye Hospital (Velemegna)", "Bidar", None),
        ("rohini-patil", "Dr. Rohini Patil", "MBBS, MS Ophthalmology", "Vishwa Hospital", "Adarsh Colony, Bidar", None),
        ("praveen-deshpande", "Dr. Praveen Deshpande", None, "Deshpande Eye Hospital", "Old Bus Stand Road, Bidar Bazar, Bidar", None),
        ("uzma-nausheen", "Dr. Uzma Nausheen", "MBBS, MS Ophthalmology", "K K Health Care", "Gandhi Gunj, Bidar", None),
    ],
    "Cardiology": [
        ("nitin-gudage", "Dr. Nitin Gudage", "MBBS, MD, DM Cardiology", "Gudage Hospital", "KEB Road, Nandi Colony, Bidar", None),
        ("shrikanth-reddy-bogle", "Dr. Shrikanth Reddy Bogle", "MBBS, MD, DM Cardiology", "Vishwa Hospital & Bogle Heart Centre", "Bidar", None),
        ("sharad-masudi", "Dr. Sharad Masudi", "MBBS", "Vasu Multispeciality Hospital", "BVB College Road, Bidar Bazar, Bidar", None),
        ("srikanth-reddy", "Dr. Srikanth Reddy", "Cardiologist", "Bhalke Hospital", "KEB Road, Adarsh Colony, Bidar", None),
        ("sanjeev-veereddy", "Dr. Sanjeev Veereddy", "MBBS, MD · Cardiologist", "Practice in Bidar", "Bidar, Karnataka", None),
        ("gunderao-shedole", "Dr. Gunderao B. Shedole", "Cardiologist", "Clinic near New Water Tank", "Gung Road, Bidar", None),
        ("shivaraj-birdhar", "Dr. Shivaraj Birdhar", "MBBS, MD · Cardiologist", "Listed in Bidar", "Bidar, Karnataka", None),
        ("jaya-k", "Dr. Jaya K", "MBBS, MD · Cardiologist", "Listed in Bidar", "Bidar, Karnataka", None),
    ],
    "Orthopaedics": [
        ("raghu-krishnamurthy", "Dr. Raghu Krishnamurthy", "MBBS, DNB, MS Orthopaedics", "Dr. Krishnamurthy's Hospital", "Gandhi Gunj, Bidar", None),
        ("rajesh-as", "Dr. Rajesh A.S.", "Joint Replacement & Arthroscopy", "Bhalke Hospital", "KEB Road, Bidar", None),
        ("santosh-patil", "Dr. Santosh Patil", None, "Bhalke Hospital", "KEB Road, Adarsh Colony, Bidar", None),
        ("shashikanth-bhure", "Dr. Shashikanth Bhure", None, "Bhalke Hospital", "KEB Road, Adarsh Colony, Bidar", None),
        ("nk-arun-kumar", "Dr. NK Arun Kumar", None, "Vasu Hospital & Gudage Hospital", "BVB College Road, Bidar", None),
        ("mallikarjun-yemme", "Dr. Mallikarjun Yemme", None, "Apex Hospital", "Nehru Stadium Road, Nandi Colony, Bidar", None),
        ("rajesh-sajjanshetty", "Dr. Rajesh Sajjanshetty", "MBBS, D.Ortho, DNB", "Specialist Clinic - Skin And Bone Care", "Gandhi Gunj, Bidar", None),
        ("mallikarjun-gb", "Dr. Mallikarjun GB", "MBBS, MS Ortho", "Vishwa Hospital", "Adarsh Colony, Bidar", None),
        ("rohit-ranjolkar", "Dr. Rohit Ranjolkar", "MBBS, MS Orthopaedics", "Vishwa Hospital", "Adarsh Colony, Bidar", None),
        ("madhukar-rao-b", "Dr. Madhukar Rao B", "MBBS, MS Orthopaedics", "Clinic behind Khadi Bhandar", "Bidar", None),
    ],
    "Psychiatry": [
        ("raghavendra-wagole", "Dr. Raghavendra Wagole", "MBBS, DPM NIMHANS", "Vishwa Hospital & Bank Colony Clinic", "Bidar", None),
        ("baburao-c", "Dr. Baburao C", "Psychiatrist", "Bidar Institute of Medical Sciences (BRIMS)", "Bidar", None),
        ("kulkarni-gajanan", "Dr. Kulkarni Gajanan", "MBBS, DPM, MD", "Psychiatrist listed in Bidar", "Bidar, Karnataka", None),
        ("shweta-umakant-biradar", "Dr. Shweta Umakant Biradar", "MBBS, DPM", "Psychiatrist listed in Bidar", "Bidar, Karnataka", None),
        ("aruna-b-rao", "Dr. Aruna B. Rao", "MBBS, DPM", "Psychiatrist listed in Bidar", "Bidar, Karnataka", None),
        ("amal-shareef", "Dr. Amal Shareef", "MBBS, DPM, MD", "Psychiatrist listed in Bidar", "Bidar, Karnataka", None),
        ("ritesh-sutrave", "Dr. Ritesh Sutrave", "MD", "Mind Care Clinic", "Basavakalyan, Bidar district", None),
    ],
}

DOCTORS = [
    {
        "id": f"doc-{slug}", "name": name,
        "qualification": qualification or "Qualification not listed in directory",
        "specialty": department, "experience": None, "fee": None, "feeLabel": fee_label,
        "rating": None, "clinic": clinic, "address": address,
        "distanceKm": None, "slots": list(_DEMO_SLOTS), "sampleOnly": True,
        "directoryOnly": True,
    }
    for department, clinicians in _BIDAR_DOCTORS.items()
    for slug, name, qualification, clinic, address, fee_label in clinicians
]

# Publicly listed location/schedule details found online. Hours are presented as
# directory listings and must be confirmed with the clinic; they are not live slots.
_PUBLIC_DOCTOR_DETAILS = {
    "doc-shashank-kulkarni": {"clinic": "Vishwa Hospital", "address": "Devi Colony, Bank Colony, Bidar", "contactPhones": ["+91 78291 46158", "+91 99015 61563"], "sourceName": "Vishwa Hospital", "sourceUrl": "https://vishwahospitals.com/contact-us/"},
    "doc-sunil-kalyane": {"clinic": "Vishwa Hospital", "address": "Devi Colony, Bank Colony, Bidar", "contactPhones": ["+91 78291 46158", "+91 99015 61563"], "sourceName": "Vishwa Hospital", "sourceUrl": "https://vishwahospitals.com/contact-us/"},
    "doc-vrashali-kulkarni": {"clinic": "Vishwa Hospital", "address": "Devi Colony, Bank Colony, Bidar", "contactPhones": ["+91 78291 46158", "+91 99015 61563"], "sourceName": "Vishwa Hospital · Paediatrics", "sourceUrl": "https://vishwahospitals.com/paediatric/"},
    "doc-ajay-patil": {"clinic": "Vishwa Hospital · Critical Care & Anaesthesiology", "address": "Devi Colony, Bank Colony, Bidar", "contactPhones": ["+91 78291 46158", "+91 99015 61563"], "sourceName": "Vishwa Hospital", "sourceUrl": "https://vishwahospitals.com/contact-us/"},
    "doc-shrikanth-reddy-bogle": {"clinic": "Vishwa Hospital & Bogle Heart Centre", "address": "Devi Colony, Bank Colony, Bidar", "contactPhones": ["+91 78291 46158", "+91 99015 61563"], "sourceName": "Vishwa Hospital · Cardiology", "sourceUrl": "https://vishwahospitals.com/cardiology/"},
    "doc-raghavendra-wagole": {"clinic": "Vishwa Hospital & Bank Colony Clinic", "address": "Devi Colony, Bank Colony, Bidar", "contactPhones": ["+91 78291 46158", "+91 99015 61563"], "sourceName": "Vishwa Hospital", "sourceUrl": "https://vishwahospitals.com/neuropsychiatry/"},
    "doc-rohini-patil": {"clinic": "Vishwa Hospital", "address": "Devi Colony, Bank Colony, Bidar", "contactPhones": ["+91 78291 46158", "+91 99015 61563"], "sourceName": "Vishwa Hospital", "sourceUrl": "https://vishwahospitals.com/"},
    "doc-mallikarjun-gb": {"clinic": "Vishwa Hospital", "address": "Devi Colony, Bank Colony, Bidar", "contactPhones": ["+91 78291 46158", "+91 99015 61563"], "sourceName": "Vishwa Hospital", "sourceUrl": "https://vishwahospitals.com/"},
    "doc-rohit-ranjolkar": {"clinic": "Vishwa Hospital", "address": "Devi Colony, Bank Colony, Bidar", "contactPhones": ["+91 78291 46158", "+91 99015 61563"], "sourceName": "Vishwa Hospital", "sourceUrl": "https://vishwahospitals.com/"},
    "doc-vinaykumar-biyani": {"clinic": "Biyani Skin and Hair Clinic", "address": "1st Floor, Hyderabad Road, near Basweshwar Circle, Nandi Colony, Bidar", "contactPhones": ["+91 92435 73333"], "publicHours": "Doctor listing: Mon–Sun, 11:00 AM–12:00 PM", "sourceName": "Practo / Latrexa", "sourceUrl": "https://www.latrexa.com/hospital/biyani-skin-and-hair-clinic-cosmetic-laser-centre-dr-vinaykumar-biyani-mbbs-md-dermatologist-"},
    "doc-rajshekhar-kulkarni": {"address": "Udgir Road, opposite Kamat Hotel, near Central Jail, Nawadgeri, Bidar", "contactPhones": ["+91 84824 62734", "+91 84822 22394"], "publicHours": "Public clinic listing: Mon–Sat, 10:00 AM–5:00 PM & 7:00–10:00 PM; Sun, 10:00 AM–4:00 PM", "sourceName": "BharatBiz", "sourceUrl": "https://www.bharatibiz.com/en/rajshekhar-kulkarni-skin-vd-clinic-084824-62734"},
    "doc-raghu-krishnamurthy": {"clinic": "Dr. Krishnamurthy's Hospital and Rehab Center", "address": "Near Basaveshwar Circle, Bidar", "contactPhones": ["+91 91108 19366"], "publicHours": "Public listing: Mon–Sat, 11:00 AM–2:00 PM & 7:00–9:00 PM", "sourceName": "Practo / Karnataka hospital directory", "sourceUrl": "https://www.practo.com/bidar/hospital/dr-krishnamurthy-s-hospital-and-rehab-center-bidar/doctors"},
    "doc-mallikarjun-chatnalli": {"clinic": "Basavajyothi Nethralaya", "address": "Stadium Road, Bidar", "contactPhones": ["+91 98808 87906"], "sourceName": "Karnataka hospital listing", "sourceUrl": "https://kla.kar.nic.in/council/Replies/starred/12122023/sq832%2812122023%29.pdf#page=13"},
    "doc-deepak-megur": {"clinic": "Megur Eye Care Centre", "address": "Behind Akkamahadevi College, Bidar", "contactPhones": ["+91 88844 84200", "+91 94834 42703"], "publicHours": "Main branch: Mon–Sat, 10:00 AM–3:00 PM & 4:00–8:00 PM; Sun, 10:00 AM–1:00 PM", "sourceName": "Megur Eye Care Centre", "sourceUrl": "https://megureyecare.in/doctors/"},
    "doc-bharathi-megur": {"clinic": "Megur Eye Care Centre", "address": "Behind Akkamahadevi College, Bidar", "contactPhones": ["+91 88844 84200", "+91 94834 42703"], "publicHours": "Main branch: Mon–Sat, 10:00 AM–3:00 PM & 4:00–8:00 PM; Sun, 10:00 AM–1:00 PM", "sourceName": "Megur Eye Care Centre", "sourceUrl": "https://megureyecare.in/doctors/"},
    "doc-praveen-deshpande": {"clinic": "Deshpande Netralaya", "address": "Near Karnataka Bank, Old Bus Stand Road, Bidar", "contactPhones": ["+91 88614 49056", "+91 94499 36720"], "sourceName": "Karnataka hospital listing", "sourceUrl": "https://kla.kar.nic.in/council/Replies/starred/12122023/sq832%2812122023%29.pdf#page=13"},
    "doc-nitin-gudage": {"contactPhones": ["+91 97401 97240"], "sourceName": "Gudage Hospital listing", "sourceUrl": "https://www.bharatibiz.com/en/gudage-hospital-097401-97240"},
    "doc-mallikarjun-yemme": {"clinic": "Apex Hospital", "address": "8-11-58/1, New Housing Colony, Bidar", "contactPhones": ["+91 90363 60396", "+91 81234 27711"], "sourceName": "Apex Hospital listing", "sourceUrl": "https://yappe.in/karnataka/bidar/apex-hospital-dr-mallikarjun-yemme-orthopedic-surgeon-bidar-karnataka/284617"},
    "doc-amal-shareef": {"clinic": "Hope Chest & Neuropsychiatry Hospital", "address": "Behind Nandi Petrol Pump, Bomgondeshwar Circle, Bidar", "contactPhones": ["+91 80507 80600", "+91 84822 22666"], "sourceName": "Public clinic listing (2023)", "sourceUrl": "https://www.youtube.com/watch?v=x2eKpKQuAkE"},
}
for _doctor in DOCTORS:
    _doctor.update(_PUBLIC_DOCTOR_DETAILS.get(_doctor["id"], {}))

LABS = [
    {"id": "lab-3m", "name": "3M Lab & Diagnostic Center", "address": "WG63+4XJ, Adarsh Colony, Bidar, Karnataka 585401", "facilityType": "Diagnostic & Lab", "hours": "Mon–Sun · 6:00 AM–11:00 PM", "phone": None, "nextSlot": "Today · 11:30 AM", "sampleOnly": True},
    {"id": "lab-krishna", "name": "Krishna Diagnostic", "address": "VGR8+RCQ, Manahalli Road, beside Vinayak Saree Center, Zion Colony, Bidar, Karnataka 585403", "facilityType": "Diagnostic Center", "hours": "Mon–Sun · 7:00 AM–11:00 PM", "phone": "090497 47222", "nextSlot": "Today · 1:00 PM", "sampleOnly": True},
    {"id": "lab-city-diagnostics", "name": "City Diagnostics", "address": "1-3-02, Rao Taleem, Old City Fort Area, Bidar, Karnataka 585401", "facilityType": "Medical Diagnostics", "hours": "Mon–Sun · 10:00 AM–8:00 PM", "phone": "088676 79214", "nextSlot": "Tomorrow · 8:30 AM", "sampleOnly": True},
    {"id": "lab-accurate-imaging", "name": "Accurate Imaging & Diagnostic Centre Bidar", "address": "Beside Raghavendra Temple, opposite KEB Office, Bank Colony, Bidar, Karnataka 585401", "facilityType": "CT, X-Ray & Ultrasound", "hours": "Mon 10:00 AM–9:00 PM · Tue–Sat 9:00 AM–9:00 PM · Sun 11:00 AM–2:00 PM", "phone": "074830 99099", "nextSlot": "Tomorrow · 10:00 AM", "sampleOnly": True},
    {"id": "lab-thyrocare-bidar", "name": "Thyrocare Diagnostic Lab · Blood Test Centre", "address": "581, 1st Floor, 5th Cross, below Zenex Solutions Pvt Ltd, Mailoor, Bidar, Karnataka 585403", "facilityType": "Blood Test Centre", "hours": "Open 24 hours · directory listing", "phone": "063661 27233", "nextSlot": "Today · 3:00 PM", "sampleOnly": True},
    {"id": "lab-swetha", "name": "Swetha Lab and Diagnostic", "address": "New Road from Megur Hospital to Udgir Road, Bank Colony, Bidar, Karnataka 585401", "facilityType": "Laboratory & Diagnostic", "hours": "Open 24 hours · directory listing", "phone": "084822 20242", "nextSlot": "Today · 4:00 PM", "sampleOnly": True},
    {"id": "lab-bidar-diagnostics", "name": "Bidar Lab & Diagnostics", "address": "Behind Prince Complex, near Old Sharma Sweet House, Nandi Colony, Bidar, Karnataka 585401", "facilityType": "Laboratory & Diagnostics", "hours": "Open 24 hours · directory listing", "phone": "084822 21995", "nextSlot": "Tomorrow · 9:00 AM", "sampleOnly": True},
    {"id": "lab-medlab", "name": "Medlab & Diagnostics", "address": "Thyrocare Center, Chowbara Road, opposite Dr. K. G. Patil's Clinic and Old Deccan Medical, Old City Fort Area, Bidar, Karnataka 585401", "facilityType": "Pathology & Thyrocare", "hours": "Mon–Sat 7:00 AM–8:30 PM · Sun 7:00 AM–3:00 PM", "phone": "091488 88683", "nextSlot": "Tomorrow · 11:00 AM", "sampleOnly": True},
    {"id": "lab-siddhashree", "name": "Siddhashree Speciality Lab & Diagnostics", "address": "Nehru Stadium, Shop 8-11-72/73, Asim Complex, opposite Bidar, Karnataka 585401", "facilityType": "Speciality Lab", "hours": "Mon–Sun · 6:00 AM–9:00 PM", "phone": "099805 41906", "nextSlot": "Today · 5:00 PM", "sampleOnly": True},
    {"id": "lab-gumpa", "name": "Gumpa Lab", "address": "19, Mailur Ring Road, Mailoor, Bidar, Karnataka 585403", "facilityType": "Pathology Lab", "hours": "Mon–Sun · 7:00 AM–10:00 PM", "phone": None, "nextSlot": "Tomorrow · 8:00 AM", "sampleOnly": True},
]

PHARMACIES = [
    {"id": "store-apollo-demo", "name": "Curewell Medical Store (demo listing)", "address": "Udgir Road, Bidar", "distanceKm": 1.6, "delivery": "Pickup sample", "sampleOnly": True},
    {"id": "store-green-demo", "name": "Green Cross Pharmacy (demo listing)", "address": "Gandhi Gunj, Bidar", "distanceKm": 3.3, "delivery": "Pickup sample", "sampleOnly": True},
    {"id": "store-lake-demo", "name": "Lakeview Medicals (demo listing)", "address": "Nandi Colony, Bidar", "distanceKm": 5.1, "delivery": "Delivery sample", "sampleOnly": True},
]

MEDICINES = [
    {"id": "med-paracetamol", "name": "Paracetamol (Acetaminophen)", "description": "Common brands in reference: Crocin, Dolo-650, Calpol, Pacimol", "category": "Pain, fever & inflammation", "price": None, "storeId": "store-apollo-demo", "sampleOnly": True},
    {"id": "med-ors", "name": "Oral Rehydration Salts (ORS)", "description": "Common brands in reference: Electral, P-relyte ORS", "category": "Acidity & gastrointestinal care", "price": None, "storeId": "store-green-demo", "sampleOnly": True},
    {"id": "med-saline-nasal-spray", "name": "Saline Nasal Spray (Sodium Chloride 0.9%)", "description": "Common brands in reference: Nasoclear, Otrivin Saline", "category": "Cold, cough & allergy", "price": None, "storeId": "store-lake-demo", "sampleOnly": True},
    {"id": "med-vitamin-c", "name": "Ascorbic Acid (Vitamin C 500 mg)", "description": "Common brands in reference: Limcee, Celin", "category": "Vitamins & supplements", "price": None, "storeId": "store-apollo-demo", "sampleOnly": True},
    {"id": "med-calamine", "name": "Calamine Lotion", "description": "Common brands in reference: Lacto Calamine, Caladryl", "category": "Skin care", "price": None, "storeId": "store-green-demo", "sampleOnly": True},
]

_DEMO_PRESCRIPTIONS = [
    ("prescription-01", "Dr. Anagya Rao", "Fictional profile · MBBS, MD General Medicine", "General Medicine", "08 Dec 2026", "prescriptions/demo_prescription_01_general_medicine.png"),
    ("prescription-02", "Dr. Rahul Sharma", "Fictional profile · MBBS, MD Paediatrics", "Paediatrics", "02 Dec 2026", "prescriptions/demo_prescription_02_paediatrics.png"),
    ("prescription-03", "Dr. Neha Kulkarni", "Fictional profile · MBBS, MD Dermatology", "Dermatology", "29 Nov 2026", "prescriptions/demo_prescription_03_dermatology.png"),
    ("prescription-04", "Dr. Aditi Menon", "Fictional profile · MBBS, MS Ophthalmology", "Ophthalmology", "24 Nov 2026", "prescriptions/demo_prescription_04_ophthalmology.png"),
    ("prescription-05", "Dr. Kabir Rao", "Fictional profile · MBBS, MD, DM Cardiology", "Cardiology", "18 Nov 2026", "prescriptions/demo_prescription_05_cardiology.png"),
]

_DEMO_REPORTS = [
    ("report-general-medicine", "General Medicine consultation report", "General Medicine", "reports/demo_report_general_medicine.pdf"),
    ("report-paediatrics", "Paediatric outpatient report", "Paediatrics", "reports/demo_report_paediatrics.pdf"),
    ("report-emergency-critical-care", "Emergency assessment report", "Emergency / Critical Care", "reports/demo_report_emergency_critical_care.pdf"),
    ("report-dermatology", "Dermatology consultation report", "Dermatology", "reports/demo_report_dermatology.pdf"),
    ("report-ophthalmology", "Eye clinic assessment report", "Ophthalmology", "reports/demo_report_ophthalmology.pdf"),
    ("report-cardiology", "Cardiology assessment report", "Cardiology", "reports/demo_report_cardiology.pdf"),
    ("report-orthopaedics", "Musculoskeletal assessment report", "Orthopaedics", "reports/demo_report_orthopaedics.pdf"),
    ("report-psychiatry", "Mental health consultation report", "Psychiatry", "reports/demo_report_psychiatry.pdf"),
]

RECORDS = [
    {
        "id": record_id,
        "doctorId": f"demo-doctor-{index:03d}",
        "title": "Prescription record",
        "type": "Prescription",
        "department": department,
        "doctorName": doctor_name,
        "qualification": qualification,
        "date": date,
        "provider": doctor_name,
        "summary": "Synthetic sample · no medication or diagnosis recorded.",
        "assetPath": asset_path,
        "format": "PNG image",
    }
    for index, (record_id, doctor_name, qualification, department, date, asset_path) in enumerate(_DEMO_PRESCRIPTIONS, 1)
]
RECORDS.extend(
    {
        "id": record_id,
        "title": title,
        "type": "Department report",
        "department": department,
        "doctorName": "Fictional training provider",
        "qualification": department,
        "date": "10 Dec 2026 · Sample",
        "provider": "Fictional training provider",
        "summary": "Synthetic report template · no clinical results or diagnosis.",
        "assetPath": asset_path,
        "format": "PDF document",
    }
    for record_id, title, department, asset_path in _DEMO_REPORTS
)
