const loginScreen = document.querySelector("#login-screen");
const homeScreen = document.querySelector("#home-screen");
const departmentScreen = document.querySelector("#department-screen");
const recordsScreen = document.querySelector("#records-screen");
const labsScreen = document.querySelector("#labs-screen");
const labBookingScreen = document.querySelector("#lab-booking-screen");
const medicineScreen = document.querySelector("#medicine-screen");
const doctorScreen = document.querySelector("#doctor-screen");
const slotScreen = document.querySelector("#slot-screen");
const loginForm = document.querySelector("#login-form");
const passwordInput = document.querySelector("#login-password");

if (sessionStorage.getItem("medifined-demo-login") === "yes") {
  loginScreen.hidden = true;
  homeScreen.hidden = false;
}

function showScreen(screen) {
  [loginScreen, homeScreen, departmentScreen, recordsScreen, labsScreen, labBookingScreen, medicineScreen, doctorScreen, slotScreen].forEach((item) => { item.hidden = item !== screen; });
  window.scrollTo(0, 0);
}

const departmentHeadings = {
  "General Medicine": "Connect General Physician",
  "Paediatrics": "Connect Paediatrician",
  "Emergency / critical care": "Connect Emergency Physician",
  "Dermatology": "Connect Dermatologist",
  "Ophthalmology": "Connect Ophthalmologist",
  "Cardiology": "Connect Cardiologist",
  "Orthopaedics": "Connect Orthopaedic Surgeon",
  "Psychiatry": "Connect Psychiatrist",
};
const departmentNames = {
  "General Medicine": "general medicine doctors",
  "Paediatrics": "paediatricians",
  "Emergency / critical care": "emergency medicine doctors",
  "Dermatology": "dermatologists",
  "Ophthalmology": "ophthalmologists",
  "Cardiology": "cardiologists",
  "Orthopaedics": "orthopaedic surgeons",
  "Psychiatry": "psychiatrists",
};
let selectedDepartment = "";
let departmentDoctors = [];
let selectedDoctor = null;
let selectedSlot = null;
let selectedSlotDate = "";
let patientRecords = [];
let activeRecordFilter = "prescription";
let selectedPrescriptionDoctor = null;
const addedPrescriptionStorageKey = "medifined-demo-added-prescriptions";
let demoLabs = [];
let demoProducts = [];
let demoStores = [];
let selectedLab = null;
let selectedLabTest = "";
let selectedLabDate = "";
let selectedLabTime = "";
const demoLabTestTypes = ["MRI Scan", "X-Ray", "CT Scan", "Ultrasound", "Blood Test", "Pathology Test"];
const demoLabTimes = { Today: ["10:30 AM", "1:00 PM"], Tomorrow: ["9:00 AM", "12:00 PM"] };

async function openDoctorList(department) {
  selectedDepartment = department;
  document.querySelector("#doctor-screen-title").textContent = departmentHeadings[department] || `Connect ${department} Doctor`;
  document.querySelector("#doctor-sort").value = "distance";
  document.querySelector("#doctor-list-status").textContent = "Loading Bidar directory listings…";
  document.querySelector("#doctor-results").replaceChildren();
  showScreen(doctorScreen);
  try {
    const response = await fetch("/api/demo-data");
    if (!response.ok) throw new Error("Could not load the doctor demo data.");
    const data = await response.json();
    let distances = {};
    try {
      const distanceResponse = await fetch("/api/doctor-distances");
      if (distanceResponse.ok) {
        const distanceData = await distanceResponse.json();
        if (distanceData.enabled) distances = distanceData.distances || {};
      }
    } catch (distanceError) {
      // The doctor directory remains usable when Maps routing is unavailable.
    }
    departmentDoctors = data.doctors
      .filter((doctor) => doctor.specialty === department)
      .map((doctor) => ({ ...doctor, distanceKm: distances[doctor.id] ?? null }));
    renderDoctors();
  } catch (error) {
    document.querySelector("#doctor-list-status").textContent = error.message;
  }
}

function renderDoctors() {
  const results = document.querySelector("#doctor-results");
  const status = document.querySelector("#doctor-list-status");
  const sort = document.querySelector("#doctor-sort").value;
  const query = document.querySelector("#doctor-search").value.trim().toLowerCase();
  const doctors = departmentDoctors.filter((doctor) =>
    `${doctor.name} ${doctor.qualification} ${doctor.clinic} ${doctor.address} ${doctor.specialty}`.toLowerCase().includes(query),
  ).sort((a, b) => {
    if (sort === "name") return a.name.localeCompare(b.name);
    if (sort === "distance") {
      const aDistance = Number.isFinite(a.distanceKm) ? a.distanceKm : Number.POSITIVE_INFINITY;
      const bDistance = Number.isFinite(b.distanceKm) ? b.distanceKm : Number.POSITIVE_INFINITY;
      return aDistance - bDistance;
    }
    return 0;
  });
  results.replaceChildren();
  const specialtyLabel = departmentNames[selectedDepartment] || `${selectedDepartment.toLowerCase()} doctors`;
  status.textContent = query
    ? `${doctors.length} ${specialtyLabel} match your search.`
    : `Showing ${doctors.length} ${specialtyLabel} listed in Bidar.`;
  if (!doctors.length) {
    const empty = document.createElement("p");
    empty.className = "doctor-empty-state";
    empty.textContent = "No doctors match that search. Try a name or clinic.";
    results.append(empty);
    return;
  }

  for (const doctor of doctors) {
    const card = document.createElement("article");
    card.className = "template-doctor-card";
    const avatar = document.createElement("div");
    avatar.className = "doctor-photo doctor-initials";
    avatar.setAttribute("aria-hidden", "true");
    avatar.textContent = doctor.name.replace(/^Dr\.?\s*/i, "").split(/\s+/).slice(0, 2).map((part) => part[0]).join("").toUpperCase();
    const details = document.createElement("div");
    details.className = "doctor-card-details";
    const name = document.createElement("h2");
    name.textContent = doctor.name;
    const degree = document.createElement("p");
    degree.className = "doctor-qualification";
    degree.textContent = doctor.qualification;
    const specialty = document.createElement("p");
    specialty.className = "doctor-card-specialty";
    specialty.textContent = doctor.specialty;
    const meta = document.createElement("div");
    meta.className = "doctor-meta-row";
    const fee = document.createElement("span");
    fee.textContent = doctor.feeLabel || "Fee not listed";
    meta.append(fee);
    if (Number.isFinite(doctor.distanceKm)) {
      const distance = document.createElement("span");
      distance.className = "doctor-distance-tag";
      distance.textContent = `${doctor.distanceKm.toFixed(1)} km driving distance from GNDEC`;
      meta.append(distance);
    }
    const clinic = document.createElement("p");
    clinic.className = "doctor-clinic";
    clinic.textContent = `⌖ ${doctor.clinic} · ${doctor.address}`;
    const contact = document.createElement("p");
    contact.className = "doctor-contact-summary";
    const contactLabel = document.createElement("strong");
    contactLabel.textContent = "Contact details: ";
    contact.append(contactLabel);
    if (doctor.contactPhones?.length) {
      doctor.contactPhones.forEach((phone, index) => {
        if (index) contact.append(document.createTextNode(" · "));
        const phoneLink = document.createElement("a");
        phoneLink.href = `tel:${phone.replace(/[^+\\d]/g, "")}`;
        phoneLink.textContent = phone;
        phoneLink.setAttribute("aria-label", `Call clinic at ${phone}`);
        contact.append(phoneLink);
      });
      const clinicContact = document.createElement("span");
      clinicContact.className = "doctor-contact-type";
      clinicContact.textContent = " · Clinic contact";
      contact.append(clinicContact);
    } else {
      contact.append(document.createTextNode("Not found in the public listings checked"));
    }
    let publicHours = null;
    if (doctor.publicHours) {
      publicHours = document.createElement("p");
      publicHours.className = "doctor-public-hours";
      publicHours.textContent = doctor.publicHours;
    }
    const book = document.createElement("button");
    book.type = "button";
    book.className = "doctor-book-button";
    book.textContent = "Check availability";
    book.addEventListener("click", () => {
      openSlotPicker(doctor);
    });
    const actions = document.createElement("div");
    actions.className = "doctor-card-actions";
    if (doctor.sourceUrl) {
      const source = document.createElement("a");
      source.className = "doctor-source-link";
      source.href = doctor.sourceUrl;
      source.target = "_blank";
      source.rel = "noopener noreferrer";
      source.textContent = `Listing: ${doctor.sourceName}`;
      actions.append(source);
    }
    const maps = document.createElement("a");
    maps.className = "doctor-map-link";
    maps.href = `https://www.google.com/maps/search/?api=1&query=${encodeURIComponent(`${doctor.clinic}, ${doctor.address}`)}`;
    maps.target = "_blank";
    maps.rel = "noopener noreferrer";
    maps.textContent = "Open in Maps ↗";
    actions.append(maps);
    details.append(name, degree, specialty, meta, clinic, contact);
    if (publicHours) details.append(publicHours);
    details.append(actions, book);
    card.append(avatar, details);
    results.append(card);
  }
}

function openSlotPicker(doctor) {
  selectedDoctor = doctor;
  selectedSlot = null;
  selectedSlotDate = "";
  const summary = document.querySelector("#slot-doctor-summary");
  summary.replaceChildren();
  const name = document.createElement("strong");
  name.textContent = doctor.name;
  const qualification = document.createElement("span");
  qualification.textContent = doctor.qualification;
  const clinic = document.createElement("span");
  clinic.textContent = `${doctor.clinic}, ${doctor.address}`;
  const fee = document.createElement("span");
  fee.textContent = doctor.feeLabel || "Fee not listed";
  summary.append(name, qualification, clinic, fee);
  if (Number.isFinite(doctor.distanceKm)) {
    const distance = document.createElement("span");
    distance.textContent = `${doctor.distanceKm.toFixed(1)} km driving distance from GNDEC`;
    summary.append(distance);
  }
  document.querySelector("#slot-status").textContent = "Select a date and time to continue.";
  document.querySelector("#appointment-selection").hidden = false;
  document.querySelector("#booking-confirmation").hidden = true;
  document.querySelector("#booking-progress-confirm").classList.remove("active");
  document.querySelector("#confirm-appointment").disabled = true;
  document.querySelector("#confirm-appointment").textContent = "Confirm booking";
  renderSlotDates();
  showScreen(slotScreen);
}

function renderSlotDates() {
  const dateOptions = document.querySelector("#slot-date-options");
  const timeOptions = document.querySelector("#slot-time-options");
  dateOptions.replaceChildren();
  timeOptions.replaceChildren();
  const dates = [...new Set((selectedDoctor?.slots || []).map((slot) => slot.label.split(" · ")[0]))];
  document.querySelector("#selected-date-caption").textContent = "";
  if (!dates.length) {
    document.querySelector("#slot-status").textContent = "There are no sample appointment times for this provider.";
    return;
  }
  for (const date of dates) {
    const button = document.createElement("button");
    button.type = "button";
    button.className = `selection-pill date-card${date === dates[0] ? " selected" : ""}`;
    const label = document.createElement("span");
    label.className = "date-card-label";
    label.textContent = date;
    const day = document.createElement("strong");
    const actualDate = new Date();
    if (date === "Tomorrow") actualDate.setDate(actualDate.getDate() + 1);
    day.textContent = new Intl.DateTimeFormat("en-IN", { weekday: "short", day: "numeric", month: "short" }).format(actualDate);
    button.append(label, day);
    button.addEventListener("click", () => {
      selectedSlotDate = date;
      selectedSlot = null;
      document.querySelector("#confirm-appointment").disabled = true;
      document.querySelector("#selected-date-caption").textContent = date;
      document.querySelectorAll("#slot-date-options .selection-pill").forEach((item) => item.classList.toggle("selected", item === button));
      renderSlotTimes();
      document.querySelector("#slot-status").textContent = `Choose a time for ${date}.`;
    });
    dateOptions.append(button);
  }
  selectedSlotDate = dates[0];
  document.querySelector("#selected-date-caption").textContent = dates[0];
  renderSlotTimes();
}

function renderSlotTimes() {
  const timeOptions = document.querySelector("#slot-time-options");
  timeOptions.replaceChildren();
  const slots = (selectedDoctor?.slots || []).filter((slot) => slot.label.startsWith(`${selectedSlotDate} · `));
  for (const slot of slots) {
    const button = document.createElement("button");
    button.type = "button";
    button.className = "selection-pill time-card";
    button.textContent = slot.label.split(" · ")[1];
    button.addEventListener("click", () => {
      selectedSlot = slot;
      document.querySelectorAll("#slot-time-options .selection-pill").forEach((item) => item.classList.toggle("selected", item === button));
      document.querySelector("#confirm-appointment").disabled = false;
      document.querySelector("#slot-status").textContent = `${selectedSlotDate} at ${button.textContent} selected. Review your selection, then confirm.`;
    });
    timeOptions.append(button);
  }
}

document.querySelector("#confirm-appointment")?.addEventListener("click", async () => {
  if (!selectedDoctor || !selectedSlot) return;
  const button = document.querySelector("#confirm-appointment");
  button.disabled = true;
  button.textContent = "Confirming…";
  try {
    const response = await fetch("/api/demo-appointments", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ doctorId: selectedDoctor.id, slotId: selectedSlot.id }),
    });
    const result = await response.json();
    if (!response.ok) throw new Error(result.error || "This demo time is no longer available.");
    const confirmationDetails = document.querySelector("#confirmation-details");
    confirmationDetails.replaceChildren();
    [
      ["Doctor", selectedDoctor.name],
      ["Date", formatBookingDate(selectedSlotDate)],
      ["Time", selectedSlot.label.split(" · ")[1]],
      ["Clinic", `${selectedDoctor.clinic}, ${selectedDoctor.address}`],
    ].forEach(([label, value]) => {
      const term = document.createElement("dt");
      term.textContent = label;
      const description = document.createElement("dd");
      description.textContent = value;
      confirmationDetails.append(term, description);
    });
    document.querySelector("#appointment-selection").hidden = true;
    document.querySelector("#booking-confirmation").hidden = false;
    document.querySelector("#booking-progress-confirm").classList.add("active");
  } catch (error) {
    document.querySelector("#slot-status").textContent = error.message;
    button.disabled = false;
    button.textContent = "Try this time again";
  }
});

function formatBookingDate(label) {
  const date = new Date();
  if (label === "Tomorrow") date.setDate(date.getDate() + 1);
  return `${label} · ${new Intl.DateTimeFormat("en-IN", { weekday: "long", day: "numeric", month: "long", year: "numeric" }).format(date)}`;
}

async function openRecords() {
  showScreen(recordsScreen);
  document.querySelector("#records-status").textContent = "Loading your records…";
  document.querySelector("#records-list").replaceChildren();
  try {
    const response = await fetch("/api/demo-data");
    if (!response.ok) throw new Error("Your records could not be loaded. Please try again.");
    const data = await response.json();
    let addedRecords = [];
    try {
      addedRecords = JSON.parse(localStorage.getItem(addedPrescriptionStorageKey) || "[]");
    } catch (storageError) {
      addedRecords = [];
    }
    patientRecords = [...(data.records || []), ...addedRecords];
    renderRecords();
  } catch (error) {
    document.querySelector("#records-status").textContent = error.message;
  }
}

function renderRecords() {
  const list = document.querySelector("#records-list");
  const status = document.querySelector("#records-status");
  const records = patientRecords.filter((record) => activeRecordFilter === "prescription"
    ? record.type.toLowerCase().includes("prescription")
    : !record.type.toLowerCase().includes("prescription"));
  list.replaceChildren();
  status.textContent = `${records.length} ${activeRecordFilter === "prescription" ? "prescriptions" : "department reports"}`;
  if (!records.length) {
    const empty = document.createElement("p");
    empty.className = "records-empty";
    empty.textContent = "No records in this category yet.";
    list.append(empty);
    return;
  }
  records.forEach((record) => {
    const card = document.createElement("article");
    const isPrescription = record.type.toLowerCase().includes("prescription");
    card.className = `record-card${isPrescription ? " prescription-record-card" : " report-record-card"}`;
    const icon = document.createElement("div");
    if (isPrescription) {
      icon.className = "record-avatar";
      icon.setAttribute("aria-hidden", "true");
      icon.textContent = (record.doctorName || "Demo provider").replace(/^Dr\.?\s*/i, "").split(/\s+/).slice(0, 2).map((part) => part[0]).join("").toUpperCase();
    } else {
      icon.className = "record-icon report";
      icon.setAttribute("aria-hidden", "true");
      icon.textContent = "▤";
    }
    const content = document.createElement("div");
    content.className = "record-content";
    const type = document.createElement("span");
    type.className = "record-type";
    type.textContent = isPrescription ? "PRESCRIPTION · DEMO" : `${record.department.toUpperCase()} · REPORT`;
    const title = document.createElement("h2");
    title.textContent = isPrescription ? record.doctorName : record.title;
    const details = document.createElement("p");
    details.className = "record-details";
    details.textContent = isPrescription
      ? `${record.qualification} · Consulted on: ${record.date}`
      : `${record.department} · ${record.date}`;
    const summary = document.createElement("p");
    summary.className = "record-summary";
    summary.textContent = record.summary;
    const actions = document.createElement("div");
    actions.className = "record-actions";
    const preview = document.createElement("a");
    preview.className = "record-icon-button";
    preview.href = record.previewDataUrl || `/api/demo-records/${encodeURIComponent(record.id)}/download`;
    preview.target = "_blank";
    preview.rel = "noopener noreferrer";
    preview.innerHTML = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M2.5 12s3.4-6 9.5-6 9.5 6 9.5 6-3.4 6-9.5 6-9.5-6-9.5-6Z"/><circle cx="12" cy="12" r="3"/></svg>';
    preview.title = record.format === "PDF document" ? "View report" : "View prescription";
    preview.setAttribute("aria-label", `${record.format === "PDF document" ? "View report" : "View prescription"}: ${record.title}`);
    const download = document.createElement("a");
    download.className = "record-icon-button";
    download.href = record.previewDataUrl || `/api/demo-records/${encodeURIComponent(record.id)}/download?download=1`;
    download.download = record.filename || "";
    download.innerHTML = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3v12m-5-5 5 5 5-5M4 20h16"/></svg>';
    download.title = "Download file";
    download.setAttribute("aria-label", `Download ${record.format}: ${record.title}`);
    actions.append(preview, download);
    if (isPrescription) {
      const add = document.createElement("button");
      add.type = "button";
      add.className = "record-icon-button add-prescription-button";
      add.innerHTML = '<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="2"/><path d="M12 7v10M7 12h10"/></svg>';
      add.title = "Add prescription for this doctor";
      add.setAttribute("aria-label", `Add prescription under ${record.doctorName}`);
      add.addEventListener("click", () => {
        selectedPrescriptionDoctor = record;
        const fileInput = document.querySelector("#prescription-file-input");
        fileInput.value = "";
        fileInput.click();
      });
      actions.append(add);
    }
    content.append(type, title, details, summary, actions);
    card.append(icon, content);
    list.append(card);
  });
}

async function loadServiceData() {
  const response = await fetch("/api/demo-data");
  if (!response.ok) throw new Error("Demo services could not be loaded. Please try again.");
  const data = await response.json();
  demoLabs = data.labs || [];
  demoProducts = data.medicines || [];
  demoStores = data.pharmacies || [];
}

async function openLabs() {
  showScreen(labsScreen);
  document.querySelector("#labs-status").textContent = "Loading nearby labs…";
  document.querySelector("#labs-list").replaceChildren();
  try {
    await loadServiceData();
    renderLabs();
  } catch (error) {
    document.querySelector("#labs-status").textContent = error.message;
  }
}

function renderLabs() {
  const list = document.querySelector("#labs-list");
  const query = document.querySelector("#lab-search").value.trim().toLowerCase();
  const labs = demoLabs.filter((lab) => `${lab.name} ${lab.address} ${lab.facilityType || ""}`.toLowerCase().includes(query));
  list.replaceChildren();
  document.querySelector("#labs-status").textContent = `${labs.length} nearby sample ${labs.length === 1 ? "lab" : "labs"}`;
  if (!labs.length) {
    const empty = document.createElement("p");
    empty.className = "records-empty";
    empty.textContent = "No demo labs match your search.";
    list.append(empty);
    return;
  }
  labs.forEach((lab) => {
    const card = document.createElement("article");
    card.className = "service-card";
    const icon = document.createElement("div");
    icon.className = "service-card-icon lab-icon";
    icon.setAttribute("aria-hidden", "true");
    icon.textContent = "⚗";
    const body = document.createElement("div");
    body.className = "service-card-body";
    const name = document.createElement("h2");
    name.textContent = lab.name;
    const address = document.createElement("p");
    address.className = "service-card-detail";
    address.textContent = `⌖ ${lab.address}`;
    const facilityType = document.createElement("p");
    facilityType.className = "service-type-tag";
    facilityType.textContent = lab.facilityType || "Laboratory";
    const hours = document.createElement("p");
    hours.className = "service-card-detail";
    hours.textContent = `Hours: ${lab.hours || "Call to confirm"}`;
    const slot = document.createElement("p");
    slot.className = "service-slot-tag";
    slot.textContent = `Next sample slot · ${lab.nextSlot}`;
    const map = document.createElement("a");
    map.className = "service-map-link";
    map.href = `https://www.google.com/maps/search/?api=1&query=${encodeURIComponent(`${lab.name}, ${lab.address}`)}`;
    map.target = "_blank";
    map.rel = "noopener noreferrer";
    map.textContent = "Open in Maps ↗";
    const contact = document.createElement("a");
    contact.className = "service-contact-link";
    if (lab.phone) {
      contact.href = `tel:${lab.phone.replace(/[^+\d]/g, "")}`;
      contact.textContent = `Call ${lab.phone}`;
    } else {
      contact.textContent = "Phone not listed";
      contact.setAttribute("aria-disabled", "true");
    }
    const button = document.createElement("button");
    button.type = "button";
    button.className = "service-action-button";
    button.textContent = "Select this lab";
    button.addEventListener("click", () => openLabBooking(lab));
    body.append(name, facilityType, address, hours, slot, contact, map, button);
    card.append(icon, body);
    list.append(card);
  });
}

function openLabBooking(lab) {
  selectedLab = lab;
  selectedLabTest = "";
  selectedLabDate = "";
  selectedLabTime = "";
  document.querySelector("#lab-appointment-selection").hidden = false;
  document.querySelector("#lab-booking-confirmation").hidden = true;
  document.querySelector("#lab-date-section").hidden = true;
  document.querySelector("#lab-time-section").hidden = true;
  document.querySelector("#confirm-lab-booking").disabled = true;
  document.querySelector("#lab-booking-status").textContent = "Select a test type to continue.";
  document.querySelector("#lab-progress-test").classList.remove("active");
  document.querySelector("#lab-progress-time").classList.remove("active");
  document.querySelector("#lab-progress-confirm").classList.remove("active");
  const summary = document.querySelector("#selected-lab-summary");
  summary.replaceChildren();
  const name = document.createElement("strong");
  name.textContent = lab.name;
  const facility = document.createElement("span");
  facility.textContent = lab.facilityType || "Laboratory";
  const address = document.createElement("span");
  address.textContent = lab.address;
  const hours = document.createElement("span");
  hours.textContent = `Hours: ${lab.hours || "Call to confirm"}`;
  summary.append(name, facility, address, hours);
  renderLabTestOptions();
  showScreen(labBookingScreen);
}

function renderLabTestOptions() {
  const options = document.querySelector("#lab-test-options");
  options.replaceChildren();
  demoLabTestTypes.forEach((testType) => {
    const button = document.createElement("button");
    button.type = "button";
    button.className = `selection-pill lab-test-pill${selectedLabTest === testType ? " selected" : ""}`;
    button.textContent = testType;
    button.addEventListener("click", () => {
      selectedLabTest = testType;
      selectedLabDate = "";
      selectedLabTime = "";
      document.querySelector("#lab-date-section").hidden = false;
      document.querySelector("#lab-time-section").hidden = true;
      document.querySelector("#confirm-lab-booking").disabled = true;
      document.querySelector("#lab-booking-status").textContent = `${testType} selected. Choose a date.`;
      document.querySelector("#lab-progress-test").classList.add("active");
      document.querySelector("#lab-progress-time").classList.remove("active");
      document.querySelectorAll("#lab-test-options .selection-pill").forEach((item) => item.classList.toggle("selected", item === button));
      renderLabDates();
    });
    options.append(button);
  });
}

function renderLabDates() {
  const options = document.querySelector("#lab-date-options");
  options.replaceChildren();
  Object.keys(demoLabTimes).forEach((dateLabel) => {
    const button = document.createElement("button");
    button.type = "button";
    button.className = `selection-pill date-card${selectedLabDate === dateLabel ? " selected" : ""}`;
    const label = document.createElement("span");
    label.className = "date-card-label";
    label.textContent = dateLabel;
    const date = document.createElement("strong");
    const actualDate = new Date();
    if (dateLabel === "Tomorrow") actualDate.setDate(actualDate.getDate() + 1);
    date.textContent = new Intl.DateTimeFormat("en-IN", { weekday: "short", day: "numeric", month: "short" }).format(actualDate);
    button.append(label, date);
    button.addEventListener("click", () => {
      selectedLabDate = dateLabel;
      selectedLabTime = "";
      document.querySelector("#lab-time-section").hidden = false;
      document.querySelector("#lab-selected-date-caption").textContent = dateLabel;
      document.querySelector("#lab-booking-status").textContent = `Choose a time for ${dateLabel}.`;
      document.querySelector("#lab-progress-time").classList.add("active");
      document.querySelector("#confirm-lab-booking").disabled = true;
      document.querySelectorAll("#lab-date-options .selection-pill").forEach((item) => item.classList.toggle("selected", item === button));
      renderLabTimes();
    });
    options.append(button);
  });
}

function renderLabTimes() {
  const options = document.querySelector("#lab-time-options");
  options.replaceChildren();
  (demoLabTimes[selectedLabDate] || []).forEach((time) => {
    const button = document.createElement("button");
    button.type = "button";
    button.className = `selection-pill time-card${selectedLabTime === time ? " selected" : ""}`;
    button.textContent = time;
    button.addEventListener("click", () => {
      selectedLabTime = time;
      document.querySelector("#confirm-lab-booking").disabled = false;
      document.querySelector("#lab-booking-status").textContent = `${selectedLabTest} · ${selectedLabDate} at ${time} selected. Review and confirm.`;
      document.querySelectorAll("#lab-time-options .selection-pill").forEach((item) => item.classList.toggle("selected", item === button));
    });
    options.append(button);
  });
}

async function confirmLabBooking() {
  if (!selectedLab || !selectedLabTest || !selectedLabDate || !selectedLabTime) return;
  const button = document.querySelector("#confirm-lab-booking");
  button.disabled = true;
  button.textContent = "Confirming…";
  try {
    const response = await fetch("/api/demo-lab-bookings", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ labId: selectedLab.id, testType: selectedLabTest, date: selectedLabDate, time: selectedLabTime }),
    });
    const result = await response.json();
    if (!response.ok) throw new Error(result.error || "Could not confirm this sample slot.");
    const details = document.querySelector("#lab-confirmation-details");
    details.replaceChildren();
    [["Laboratory", selectedLab.name], ["Test", selectedLabTest], ["Date", formatBookingDate(selectedLabDate)], ["Time", selectedLabTime], ["Address", selectedLab.address]].forEach(([label, value]) => {
      const term = document.createElement("dt");
      term.textContent = label;
      const description = document.createElement("dd");
      description.textContent = value;
      details.append(term, description);
    });
    document.querySelector("#lab-appointment-selection").hidden = true;
    document.querySelector("#lab-booking-confirmation").hidden = false;
    document.querySelector("#lab-progress-confirm").classList.add("active");
  } catch (error) {
    button.disabled = false;
    button.textContent = "Try confirmation again";
    document.querySelector("#lab-booking-status").textContent = error.message;
  }
}

async function openMedicineStore() {
  showScreen(medicineScreen);
  document.querySelector("#medicine-status").textContent = "Loading demo products…";
  document.querySelector("#medicine-list").replaceChildren();
  try {
    await loadServiceData();
    renderMedicines();
  } catch (error) {
    document.querySelector("#medicine-status").textContent = error.message;
  }
}

function renderMedicines() {
  const list = document.querySelector("#medicine-list");
  const query = document.querySelector("#medicine-search").value.trim().toLowerCase();
  const products = demoProducts.map((product) => ({
    ...product,
    store: demoStores.find((store) => store.id === product.storeId),
  })).filter(({ name, description, store }) => `${name} ${description} ${store?.name || ""} ${store?.address || ""}`.toLowerCase().includes(query));
  list.replaceChildren();
  document.querySelector("#medicine-status").textContent = `${products.length} sample products from nearby stores`;
  if (!products.length) {
    const empty = document.createElement("p");
    empty.className = "records-empty";
    empty.textContent = "No demo products match your search.";
    list.append(empty);
    return;
  }
  products.forEach((product) => {
    const card = document.createElement("article");
    card.className = "service-card medicine-card";
    const icon = document.createElement("div");
    icon.className = "service-card-icon medicine-icon";
    icon.setAttribute("aria-hidden", "true");
    icon.textContent = "＋";
    const body = document.createElement("div");
    body.className = "service-card-body";
    const name = document.createElement("h2");
    name.textContent = product.name;
    const description = document.createElement("p");
    description.className = "service-card-detail";
    description.textContent = product.description;
    const store = document.createElement("p");
    store.className = "service-card-detail";
    store.textContent = `${product.store?.name || "Demo medical store"} · ${product.store?.address || "Bidar"} · stock not verified`;
    const price = document.createElement("p");
    price.className = "medicine-price";
    price.textContent = Number.isFinite(product.price) ? `₹${product.price} · sample price` : "Price not listed in the reference";
    const category = document.createElement("p");
    category.className = "service-type-tag";
    category.textContent = product.category || "OTC reference";
    const map = document.createElement("a");
    map.className = "service-map-link";
    map.href = `https://www.google.com/maps/search/?api=1&query=${encodeURIComponent(`${product.store?.name || "medical store"}, ${product.store?.address || "Bidar"}`)}`;
    map.target = "_blank";
    map.rel = "noopener noreferrer";
    map.textContent = "View store in Maps ↗";
    const button = document.createElement("button");
    button.type = "button";
    button.className = "service-action-button";
    button.textContent = "Place demo order";
    button.addEventListener("click", () => placeDemoOrder(product, button));
    body.append(name, category, description, store, price, map, button);
    card.append(icon, body);
    list.append(card);
  });
}

async function placeDemoOrder(product, button) {
  button.disabled = true;
  button.textContent = "Placing…";
  try {
    const response = await fetch("/api/demo-orders", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ medicineId: product.id }),
    });
    const result = await response.json();
    if (!response.ok) throw new Error(result.error || "Could not place this sample order.");
    button.textContent = "Demo order placed ✓";
    document.querySelector("#medicine-status").textContent = `${result.message} No payment or delivery was created.`;
  } catch (error) {
    button.disabled = false;
    button.textContent = "Try again";
    document.querySelector("#medicine-status").textContent = error.message;
  }
}

document.querySelector("#prescription-file-input")?.addEventListener("change", (event) => {
  const file = event.currentTarget.files?.[0];
  if (!file || !selectedPrescriptionDoctor) return;
  const allowedTypes = ["application/pdf", "image/png", "image/jpeg"];
  if (!allowedTypes.includes(file.type)) {
    document.querySelector("#records-status").textContent = "Choose a PDF, PNG, or JPG prescription file.";
    return;
  }
  if (file.size > 1024 * 1024) {
    document.querySelector("#records-status").textContent = "For this browser-only demo, choose a file smaller than 1 MB.";
    return;
  }
  const reader = new FileReader();
  reader.addEventListener("load", () => {
    const addedRecord = {
      id: `added-${Date.now()}`,
      doctorId: selectedPrescriptionDoctor.doctorId,
      title: "Added prescription",
      type: "Prescription",
      department: selectedPrescriptionDoctor.department,
      doctorName: selectedPrescriptionDoctor.doctorName,
      qualification: selectedPrescriptionDoctor.qualification,
      date: new Intl.DateTimeFormat("en-IN", { day: "2-digit", month: "short", year: "numeric" }).format(new Date()),
      provider: selectedPrescriptionDoctor.doctorName,
      summary: "Added file · saved in this browser under this doctor.",
      format: file.type === "application/pdf" ? "PDF document" : file.type === "image/png" ? "PNG image" : "JPEG image",
      filename: file.name,
      previewDataUrl: reader.result,
      addedByUser: true,
    };
    try {
      const savedRecords = JSON.parse(localStorage.getItem(addedPrescriptionStorageKey) || "[]");
      savedRecords.push(addedRecord);
      localStorage.setItem(addedPrescriptionStorageKey, JSON.stringify(savedRecords));
      patientRecords.push(addedRecord);
      renderRecords();
      document.querySelector("#records-status").textContent = `Added under ${selectedPrescriptionDoctor.doctorName}. Stored in this browser only.`;
    } catch (storageError) {
      document.querySelector("#records-status").textContent = "This browser could not save the file. Remove a sample upload or choose a smaller file.";
    }
  });
  reader.readAsDataURL(file);
});

loginForm?.addEventListener("submit", (event) => {
  event.preventDefault();
  if (!loginForm.reportValidity()) return;
  sessionStorage.setItem("medifined-demo-login", "yes");
  showScreen(homeScreen);
});

document.querySelector("#toggle-password")?.addEventListener("click", (event) => {
  const button = event.currentTarget;
  const showing = passwordInput.type === "text";
  passwordInput.type = showing ? "password" : "text";
  button.setAttribute("aria-label", showing ? "Show password" : "Hide password");
});

document.querySelector("#create-account-button")?.addEventListener("click", () => {
  document.querySelector("#login-message").textContent = "Account registration will be added after the demo login screen is reviewed.";
});

document.querySelector("#department-back")?.addEventListener("click", () => showScreen(homeScreen));
document.querySelector("#records-back")?.addEventListener("click", () => showScreen(homeScreen));
document.querySelector("#labs-back")?.addEventListener("click", () => showScreen(homeScreen));
document.querySelector("#lab-booking-back")?.addEventListener("click", () => showScreen(labsScreen));
document.querySelector("#lab-confirmation-back")?.addEventListener("click", () => showScreen(labsScreen));
document.querySelector("#confirm-lab-booking")?.addEventListener("click", confirmLabBooking);
document.querySelector("#medicine-back")?.addEventListener("click", () => showScreen(homeScreen));
document.querySelector("#doctor-back")?.addEventListener("click", () => showScreen(departmentScreen));
document.querySelector("#slot-back")?.addEventListener("click", () => openDoctorList(selectedDepartment));
document.querySelector("#confirmation-back-to-home")?.addEventListener("click", () => showScreen(homeScreen));
document.querySelectorAll("[data-specialty]").forEach((button) => {
  button.addEventListener("click", () => openDoctorList(button.dataset.specialty));
});
document.querySelector("#doctor-sort")?.addEventListener("change", renderDoctors);
document.querySelector("#doctor-search")?.addEventListener("input", renderDoctors);
document.querySelector("#lab-search")?.addEventListener("input", renderLabs);
document.querySelector("#medicine-search")?.addEventListener("input", renderMedicines);
document.querySelectorAll("[data-record-filter]").forEach((button) => {
  button.addEventListener("click", () => {
    activeRecordFilter = button.dataset.recordFilter;
    document.querySelectorAll("[data-record-filter]").forEach((item) => {
      item.classList.toggle("active", item === button);
      item.setAttribute("aria-selected", item === button ? "true" : "false");
    });
    renderRecords();
  });
});

let toastTimer;
document.querySelectorAll("[data-flow]").forEach((button) => {
  button.addEventListener("click", () => {
    if (button.dataset.flow === "appointments") {
      showScreen(departmentScreen);
      return;
    }
    if (button.dataset.flow === "records") {
      openRecords();
      return;
    }
    if (button.dataset.flow === "labs") {
      openLabs();
      return;
    }
    if (button.dataset.flow === "medicine") {
      openMedicineStore();
      return;
    }
    let toast = document.querySelector(".home-toast");
    if (!toast) {
      toast = document.createElement("div");
      toast.className = "home-toast";
      toast.setAttribute("role", "status");
      homeScreen.append(toast);
    }
    toast.textContent = `${button.textContent.trim().replace(/\s+/g, " ")} screen is next in the walkthrough.`;
    clearTimeout(toastTimer);
    toastTimer = setTimeout(() => toast.remove(), 2300);
  });
});
