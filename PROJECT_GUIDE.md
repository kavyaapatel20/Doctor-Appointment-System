# Medicare Doctor Appointment System - Project Guide

## 📌 Project Overview
**Project Name:** Medicare - Doctor Appointment Web Application
**Role:** Full Stack Developer
**Description:** A comprehensive, patient-centric healthcare platform designed to bridge the gap between patients and medical professionals. The system handles end-to-end appointment scheduling, internal doctor-patient messaging, secure role-based access, and digital prescriptions.

## 🛠️ Technology Stack
- **Backend Framework:** Python (Django)
- **Frontend Architecture:** HTML5, CSS3, JavaScript (Vanilla), Django Templates
- **Database:** SQLite (Development) / PostgreSQL/MySQL (Production ready)
- **Authentication:** Django Authentication System with customized User models for Role-Based Access Control (RBAC).

## 🚀 Key Features & Modules Built

### 1. Advanced Role-Based Access Control (RBAC)
- Built a `CustomUser` model inheriting from `AbstractUser` to support multiple roles: **Patient**, **Doctor**, and **Admin**.
- Implemented customized login and registration flows handling polymorphic user profiles seamlessly.
- **Account Management:** Developed comprehensive user profile management, including password recovery flows and secure permanent account deletion.

### 2. Appointment Management Engine
- **Search & Filter:** Developed a "Find Doctors" module (restricted to patients) to search doctors by specialty, availability, and consulting fees.
- **Booking System:** Engineered robust appointment scheduling matching patient dates with doctor availability windows. Incorporated status tracking (`Pending`, `Confirmed`, `Completed`, `Cancelled`).

### 3. Integrated Payment System
- Designed a scalable `Payment` model linked directly to appointments.
- Developed mock payment flows ensuring appointments are confirmed post-payment. Tracks transactions (`Pending`, `Success`, `Failed`, `Refunded`).

### 4. Patient-Doctor Communication (Chat/Messaging)
- Implemented an internal messaging system allowing text communication between patients and their assigned doctors.
- Used foreign keys linking the sender and receiver directly to the `CustomUser` model.

### 5. Notification & Review System
- **Notifications:** Engineered a notification system to alert users of appointment status changes and new messages. Handled unread counts natively on the User model using a Django `@property`.
- **Reviews:** Implemented a feedback loop allowing patients to rate and leave comments for doctors, enhancing platform trust and reliability.

### 6. Digital Prescriptions
- Developed a protected module allowing doctors to issue digital prescriptions attached to completed appointments, securing patient medical data.

## 🗄️ Database Schema & Architecture
- `CustomUser`: Extended Django's native auth model, adding roles (`patient`, `doctor`, `admin`), profile photos, and contact info.
- `Patient` & `Doctor`: Profile models utilizing a `OneToOneField` mapping to `CustomUser`. They contain role-specific data (e.g., medical history for patients vs. consulting fees and available timings for doctors).
- `Appointment`: The core relational junction connecting `Patient` and `Doctor` with Date/Time constraints and state tracking.
- `Payment`, `Prescription`: Have `OneToOneField` relations to `Appointment`, ensuring strict 1:1 mapping of an appointment to its billing and medical notes.
- `Message`: Connects users with self-referential relations (`sender`, `receiver` pointing to `CustomUser`).
- `Review`: Maps patients to doctors with 1-5 rating systems.
- `Notification`: A generic alert table pointing to `CustomUser`.

---

## 💼 How to Showcase on Your Resume

**Software Engineer / Full Stack Developer**
**Medicare - Healthcare Scheduling Platform** | *Django, Python, SQLite, HTML/CSS/JS*

- Architected and deployed a multi-tenant healthcare appointment booking system utilizing Django, facilitating structured scheduling between medical professionals and patients.
- Implemented a robust Role-Based Access Control (RBAC) system by extending Django’s `AbstractUser`, securely segregating capabilities for Patients, Doctors, and Administrators.
- Engineered a fully functional appointment lifecycle engine complete with digital prescriptions, 5-star doctor review mechanisms, and integrated payment pipelines.
- Developed an internal bidirectional messaging service and an integrated notification system, increasing user engagement and reducing appointment no-shows.
- Designed an optimized relational database schema (SQLite) employing One-to-One and Foreign Key constraints to maintain high data integrity across profiles, appointments, and billing modules.

---

## 🎤 Expected Interview Questions & How to Answer Them

### **Q1: How did you handle user roles and authentication in Django?**
**Answer:** "I extended Django's default `AbstractUser` to create a `CustomUser` model containing a `role` field with rigid choices (`patient`, `doctor`, `admin`). I then created separate `Patient` and `Doctor` profile models linked to the `CustomUser` via a `OneToOneField`. This allowed me to keep the authentication logic globally centralized while perfectly isolating role-specific data such as medical history or consultation fees."

### **Q2: How did you restrict views based on user roles? (e.g., only patients can book)**
**Answer:** "I utilized Django’s decorator ecosystem, primarily combining `@login_required` with custom decorators or mixins. For instance, in views where only a patient should have access, the view validates `if request.user.role == 'patient'`. If they are not a patient, they immediately receive a 403 Forbidden response or are redirected to a safe dashboard."

### **Q3: Explain the relationship between your Appointment, Payment, and Prescription models.**
**Answer:** "The `Appointment` model serves as the central entity with `ForeignKey` relationships mapping to both a `Patient` and a `Doctor`. For `Payment` and `Prescription`, I specifically used a `OneToOneField` pointing back to the `Appointment`. This strict 1-to-1 relationship mathematically ensures one appointment can only be billed once and have exactly one unique prescription attached to it, completely preventing data duplication."

### **Q4: How did you implement notifications and efficiently calculate unread counts?**
**Answer:** "I created a `Notification` model linked via `ForeignKey` to the user entity. To performantly get unread notifications without making heavy view-layer queries, I attached a `@property` decorator to the `CustomUser` model named `unread_notifications_count`. This property returns `self.notifications.filter(is_read=False).count()`. This approach allowed me to elegantly access `{{ user.unread_notifications_count }}` directly anywhere in my Django templates."

### **Q5: What challenges did you face and how did you resolve them?**
**Answer:** "One major challenge was managing the complexity of polymorphic profiles during registration. Since Django requires a User instance to exist *before* a related Profile can be instantiated, creating a user and their Patient or Doctor profile had to be resilient. I utilized Django's atomic database transactions (`with transaction.atomic():`) in the custom Registration Form to ensure both the User and Profile were created simultaneously. If the profile creation failed for any validation reason, the transaction automatically rolled back, successfully preventing the database from accumulating 'orphaned' User accounts."
