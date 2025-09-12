# Harmony Hospital Management System

A modern, role-based Django web application for managing hospital operations, including patients, staff, billing, inventory, and prescriptions.

---

## Features

- **Role-Based Dashboards:** Separate dashboards for doctors, nurses, admins, and general staff.
- **Patient Management:** Register, update, and view patient records.
- **Staff Management:** Manage staff profiles and roles.
- **Billing:** Invoice creation, payment tracking, and billing reports.
- **Inventory:** Track medical supplies and stock updates.
- **Prescriptions:** Create and manage patient prescriptions.
- **Authentication:** Secure login, logout, registration, and password management.
- **Responsive UI:** Modern Bootstrap-based interface, mobile-friendly.
- **Analytics:** Visual dashboards for appointments, revenue, and more.

---

## Project Structure

```
dispensary_project/
│
├── billing/
├── inventory/
├── patients/
├── prescriptions/
├── staff/
├── static/
├── templates/
│   ├── base.html
│   ├── dashboard.html
│   ├── dashboard_analytics.html
│   └── registration/
├── utils/
├── manage.py
├── requirements.txt
├── render.yaml
└── settings.py
```

---

## Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/yourusername/harmony-hospital.git
cd harmony-hospital/dispensary_project
```

### 2. Install Dependencies

```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 3. Apply Migrations

```bash
python manage.py migrate
```

### 4. Create a Superuser

```bash
python manage.py createsuperuser
```

### 5. Run the Development Server

```bash
python manage.py runserver
```

Visit [http://127.0.0.1:8000/](http://127.0.0.1:8000/) in your browser.

---

## Deployment (Render.com)

- See `render.yaml` for Render deployment configuration.
- Set environment variables: `DJANGO_SECRET_KEY`, `DEBUG=False`, and `DATABASE_URL` (if using PostgreSQL).
- Static files are handled with WhiteNoise and `collectstatic`.

---

## Usage

- Log in as admin to access all features.
- Staff, doctors, and nurses see dashboards and features based on their roles.
- Use the navigation bar to access patients, staff, billing, inventory, and prescriptions.

---

## Customization

- **Roles:** Edit `Profile` model in `patients/models.py` (or your user profile app) to add or change roles.
- **Permissions:** Use decorators in `utils/decorators.py` to restrict views by role.
- **Templates:** Customize UI in the `templates/` directory.

---

## Contributing

Pull requests are welcome! For major changes, please open an issue first to discuss what you would like to change.

---

## License

[MIT](LICENSE)

---

## Credits

- Built with [Django](https://www.djangoproject.com/) and [Bootstrap](https://getbootstrap.com/).