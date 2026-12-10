from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import json, zipfile

ROOT = Path(__file__).parent / "medifined_demo_training_pack"
IMG_DIR = ROOT / "prescription_images"
PDF_DIR = ROOT / "department_reports"
IMG_DIR.mkdir(parents=True, exist_ok=True)
PDF_DIR.mkdir(parents=True, exist_ok=True)

DEPTS = [
    ("general_medicine", "General Medicine", "Outpatient consultation report"),
    ("paediatrics", "Paediatrics", "Paediatric outpatient report"),
    ("emergency_critical_care", "Emergency / Critical Care", "Emergency assessment report"),
    ("dermatology", "Dermatology", "Dermatology consultation report"),
    ("ophthalmology", "Ophthalmology", "Eye clinic assessment report"),
    ("cardiology", "Cardiology", "Cardiology assessment report"),
    ("orthopaedics", "Orthopaedics", "Musculoskeletal assessment report"),
    ("psychiatry", "Psychiatry", "Mental health consultation report"),
]
PRESCRIPTIONS = [
    ("general_medicine", "General Medicine", "Dr. Anagya Rao"),
    ("paediatrics", "Paediatrics", "Dr. Rahul Sharma"),
    ("dermatology", "Dermatology", "Dr. Neha Kulkarni"),
    ("ophthalmology", "Ophthalmology", "Dr. Aditi Menon"),
    ("cardiology", "Cardiology", "Dr. Kabir Rao"),
]

def font(size, bold=False):
    candidates = [
        r"C:\Windows\Fonts\arialbd.ttf" if bold else r"C:\Windows\Fonts\arial.ttf",
        r"C:\Windows\Fonts\segoeuib.ttf" if bold else r"C:\Windows\Fonts\segoeui.ttf",
    ]
    for f in candidates:
        if Path(f).exists(): return ImageFont.truetype(f, size)
    return ImageFont.load_default()

def wrap(draw, text, fnt, width):
    words, lines, line = text.split(), [], ""
    for word in words:
        trial = (line + " " + word).strip()
        if draw.textbbox((0, 0), trial, font=fnt)[2] <= width: line = trial
        else:
            if line: lines.append(line)
            line = word
    if line: lines.append(line)
    return lines

def draw_wrapped(draw, xy, text, fnt, fill, width, gap=8):
    x, y = xy
    for line in wrap(draw, text, fnt, width):
        draw.text((x, y), line, font=fnt, fill=fill)
        y += fnt.size + gap
    return y

def make_prescription(i, key, dept, doctor):
    W, H = 1400, 1800
    im = Image.new("RGB", (W, H), "#f6faf9")
    d = ImageDraw.Draw(im)
    navy, teal, muted = "#16343b", "#248d91", "#5c7378"
    d.rounded_rectangle((55, 55, W-55, H-55), radius=34, fill="white", outline="#d5e7e4", width=3)
    d.rounded_rectangle((55, 55, W-55, 255), radius=34, fill="#e5f5f2")
    d.rectangle((55, 205, W-55, 255), fill="#e5f5f2")
    d.text((100, 92), "MEDIFINED  |  TRAINING DATASET", font=font(50, True), fill=navy)
    d.text((100, 168), f"PRESCRIPTION MOCKUP  ·  SAMPLE {i:02d}", font=font(29, True), fill=teal)
    d.rounded_rectangle((90, 290, W-90, 420), radius=20, fill="#fff0ed", outline="#f2b1a7", width=3)
    d.text((125, 315), "SYNTHETIC DEMO — NOT A VALID PRESCRIPTION", font=font(32, True), fill="#a33b31")
    d.text((125, 365), "Not for clinical use, dispensing, or treatment decisions.", font=font(25), fill="#743b35")
    y = 475
    fields = [
        ("Department", dept),
        ("Training record ID", f"MF-RX-{i:03d}"),
        ("Patient", "FICTIONAL TRAINING PATIENT"),
        ("Date of birth", "Not collected in this sample"),
        ("Clinician", f"{doctor} (fictional demo clinician)"),
        ("Encounter date", "2026-12-10 (sample date)"),
        ("Medication", "DEMO PLACEHOLDER — NO MEDICATION ORDERED"),
        ("Dose / route / frequency / duration", "N/A — intentionally left blank"),
        ("Pharmacy", "Not specified"),
    ]
    for label, value in fields:
        d.text((110, y), label.upper(), font=font(22, True), fill=muted)
        y = draw_wrapped(d, (110, y+34), value, font(31, label == "Medication"), navy, W-250, 7) + 25
        d.line((110, y-8, W-110, y-8), fill="#e4edeb", width=2)
    d.rounded_rectangle((100, y+5, W-100, y+220), radius=20, fill="#f0f7f5")
    d.text((135, y+32), "TRAINING NOTES", font=font(25, True), fill=teal)
    draw_wrapped(d, (135, y+78), "This image is a layout and data-capture example only. No diagnosis, medication, dosage, signature, or clinical instruction is provided.", font(25), navy, W-300, 9)
    d.text((100, H-130), "All names and content are fictional. Synthetic record for software testing only.", font=font(21), fill=muted)
    out = IMG_DIR / f"demo_prescription_{i:02d}_{key}.png"
    im.save(out, optimize=True)
    return out

def make_pdf(key, dept, report_type):
    # Render a letter-sized page as vector-free high-resolution image PDF via Pillow.
    W, H = 1700, 2200
    im = Image.new("RGB", (W, H), "white")
    d = ImageDraw.Draw(im)
    navy, teal, muted = "#16343b", "#248d91", "#5c7378"
    d.rectangle((0, 0, W, 255), fill="#e5f5f2")
    d.text((100, 55), "MEDIFINED  |  TRAINING DATASET", font=font(48, True), fill=navy)
    d.text((100, 140), "SYNTHETIC DEPARTMENT REPORT", font=font(30, True), fill=teal)
    y = 300
    d.text((100, y), report_type, font=font(42, True), fill=navy); y += 95
    d.rounded_rectangle((90, y, W-90, y+155), radius=18, fill="#fff0ed", outline="#e3a59c", width=3)
    d.text((125, y+25), "NOT A MEDICAL REPORT — NOT FOR CLINICAL USE", font=font(31, True), fill="#a33b31")
    d.text((125, y+80), "Synthetic sample. No real patient or provider information.", font=font(25), fill="#743b35")
    y += 170
    entries = [
        ("Department", dept),
        ("Record ID", f"MF-RPT-{key.upper()}-001"),
        ("Patient", "FICTIONAL TRAINING PATIENT"),
        ("Provider", "Fictional training provider"),
        ("Report status", "Sample / not clinically verified"),
        ("Report category", report_type),
        ("Encounter date", "2026-12-10 (sample date)"),
        ("Reason for encounter", "Training placeholder — no real clinical indication"),
        ("Tests / observations", "No clinical tests or measurements included"),
        ("Findings", "Intentionally blank. This sample contains no clinical result."),
        ("Diagnosis / impression", "Not assigned — this is not a diagnosis"),
        ("Plan / follow-up", "Intentionally blank; no care instructions are provided."),
        ("Source / author", "Synthetic demo record generated for application testing"),
    ]
    for idx, (label, value) in enumerate(entries):
        d.rounded_rectangle((95, y, W-95, y+92), radius=12, fill="#f4f8f7" if idx % 2 == 0 else "white", outline="#e2ecea", width=2)
        d.text((125, y+14), label.upper(), font=font(19, True), fill=muted)
        draw_wrapped(d, (650, y+18), value, font(24, label in ("Department", "Diagnosis / impression")), navy, W-790, 4)
        y += 100
    note_y = y+18
    d.rounded_rectangle((95, note_y, W-95, note_y+120), radius=16, fill="#fff7e8", outline="#edd5a6", width=2)
    draw_wrapped(d, (125, note_y+22), "Training-only artifact. Do not upload into a live patient chart, present as a real result, or use for diagnosis or treatment.", font(23, True), "#654b16", W-300, 6)
    d.text((100, H-75), "MEDIFINED DEMO  ·  FICTIONAL CONTENT  ·  NO REAL HEALTH DATA", font=font(20, True), fill=teal)
    out = PDF_DIR / f"demo_report_{key}.pdf"
    im.save(out, "PDF", resolution=150.0)
    return out

rx_files = [make_prescription(i, key, dept, doctor) for i, (key, dept, doctor) in enumerate(PRESCRIPTIONS, 1)]
pdf_files = [make_pdf(*d) for d in DEPTS]
seed = {
    "dataset": "Medifined synthetic demo records",
    "clinical_use": False,
    "prescriptions": [
        {
            "id": f"MF-RX-{i:03d}",
            "doctor_id": f"demo-doctor-{i:03d}",
            "doctor_name": doctor,
            "department": dept,
            "patient_reference": "FICTIONAL TRAINING PATIENT",
            "medication": None,
            "dosage_instruction": None,
            "diagnosis_or_impression": None,
            "image_path": f"prescription_images/{path.name}",
        }
        for i, ((key, dept, doctor), path) in enumerate(zip(PRESCRIPTIONS, rx_files), 1)
    ],
    "reports": [
        {
            "id": f"MF-RPT-{key.upper()}-001",
            "department": dept,
            "report_type": report_type,
            "status": "sample-not-clinically-verified",
            "patient_reference": "FICTIONAL TRAINING PATIENT",
            "findings": None,
            "diagnosis_or_impression": None,
            "pdf_path": f"department_reports/demo_report_{path.name.removeprefix('demo_report_')}",
        }
        for (key, dept, report_type), path in zip(DEPTS, pdf_files)
    ],
}
(ROOT / "database_seed.json").write_text(json.dumps(seed, indent=2), encoding="utf-8")
manifest = {
    "dataset": "Medifined synthetic demo records",
    "purpose": "UI, database schema, upload, preview, OCR and download workflow testing only",
    "clinical_use": False,
    "privacy": "No real patient/provider identities or real clinical data included",
    "departments": [d[1] for d in DEPTS],
    "prescription_images": [p.name for p in rx_files],
    "department_report_pdfs": [p.name for p in pdf_files],
    "note": "The five prescription images are synthetic doctor-linked mockups and intentionally contain no medication order, diagnosis, dosage, or treatment instruction. One non-clinical report template is provided for each department."
}
(ROOT / "manifest.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")
(ROOT / "README.txt").write_text(
    "MEDIFINED SYNTHETIC DEMO TRAINING PACK\n\n"
    "Contains 5 prescription-style PNG mockups and 8 department report PDFs matching the app's department list.\n"
    "All records are synthetic placeholders for UI, schema, upload, preview, OCR and download flow testing.\n"
    "No real patient/provider information, diagnosis, clinical results, medications, dose, or treatment instructions are included.\n"
    "Do not use these examples for clinical care, dispensing, or as genuine medical records.\n",
    encoding="utf-8"
)
zip_path = ROOT.with_suffix(".zip")
with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as z:
    for p in ROOT.rglob("*"):
        if p.is_file(): z.write(p, p.relative_to(ROOT.parent))
print(json.dumps({"folder": str(ROOT), "zip": str(zip_path), "prescription_images": len(rx_files), "department_reports": len(pdf_files), "files": [str(x) for x in rx_files + pdf_files]}, indent=2))
