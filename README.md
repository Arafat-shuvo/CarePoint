# CarePoint — Static Healthcare Website

A responsive, 10-page healthcare website built with HTML, CSS, vanilla JavaScript and a small Python development server. It is a front-end demonstration project; it does not provide medical services or store patient data.

## Pages

1. Home — `index.html`
2. About — `about.html`
3. Services — `services.html`
4. Doctors — `doctors.html`
5. Doctor Profile — `doctor-details.html`
6. Appointment Request — `appointment.html`
7. Prescription Information — `prescription.html`
8. Departments — `departments.html`
9. Health Library — `health-library.html`
10. Contact — `contact.html`

## Run with Python

Python 3.8+ is recommended. No third-party packages are required.

```bash
python app.py
```

Open [http://localhost:8000](http://localhost:8000) in your browser. You can also use `python -m http.server 8000` from the project directory.

## Features

- Responsive layout for desktop, tablet and mobile.
- Shared navigation and footer across all pages.
- Doctor directory and sample doctor profile.
- Appointment request form with browser-side validation and local confirmation.
- Prescription reference demo form (no real prescription lookup).
- Contact form with browser-side validation.
- Accessible labels, semantic HTML and mobile navigation.

## Important limitations

This is a static front-end website. Forms only validate in the browser and display a demo confirmation; they do not send emails, create appointments, look up prescriptions, authenticate users or save information. Doctor profiles, contact details and service information are fictional placeholders. Do not enter real patient or medical information. This website is not a substitute for professional medical advice or emergency care.

## Project structure

```text
assessment3/
├── app.py
├── index.html
├── about.html
├── services.html
├── doctors.html
├── doctor-details.html
├── appointment.html
├── prescription.html
├── departments.html
├── health-library.html
├── contact.html
└── assets/
    ├── css/style.css
    └── js/main.js
```
