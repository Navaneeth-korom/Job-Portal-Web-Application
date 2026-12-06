# JobPortal — Role-Based Recruitment & Job Board Web Application

> **Status:** 🚧 **In Progress** — Core backend architecture, database models, role-based access mixins, CRUD views, and application status workflows are complete; remaining frontend HTML templates are currently being finalized prior to merging into `main`.

JobPortal is a full-stack recruitment web application built with Django and PostgreSQL that connects job seekers and employers through role-specific workflows, company profile management, job postings, and end-to-end application status tracking.

---

## Key Features (Implemented)

- **Custom Role-Based Authentication:** Extended Django's user model (`CustomUser`) with email-based login and distinct `JOB_SEEKER` and `EMPLOYER` roles, automatically provisioning `JobSeekerProfile` and `EmployerProfile` records via Django signals.
- **Employer Job & Company Management:** Employers can create and manage their `Company` profile and perform full CRUD operations on `Job` listings protected by custom `EmployerCompanyMixin` access controls.
- **Job Discovery & Application Tracking:** Job seekers can browse active listings, submit applications with resume attachments (`JobApplication`), and track application statuses via `JobseekerJobsMixin`.
- **Applicant Review Pipeline:** Employers can inspect applicants per job posting (`EmployerJobDetailView`) and update application statuses (`update_application_status`) directly from the job detail view.
- **Database Integrity & Query Optimization:** Enforced duplicate-application prevention at the database level using `UniqueConstraint` and eliminated N+1 queries across job and applicant listings using `select_related()`.

---

## Roadmap & Remaining Work

- [x] Custom user authentication, role models, and post-save profile signals
- [x] Company profile and job listing CRUD with role-based access mixins
- [x] Job application submission, duplicate prevention (`UniqueConstraint`), and applicant status management
- [ ] Complete remaining frontend HTML templates and merge feature branch into `main`

---

## Tech Stack

- **Backend:** Python, Django (Class-Based Views & Custom Mixins)
- **Database:** PostgreSQL
- **Frontend:** HTML, CSS, JavaScript, Bootstrap
- **Configuration & Tooling:** `python-dotenv`, Git, GitHub

---

## Core Data Models

- **`CustomUser` / `JobSeekerProfile` / `EmployerProfile`:** Role-based user accounts and profile extensions managed via post-save signals.
- **`Company`:** Organization profiles linked to employer accounts.
- **`Job`:** Role postings with descriptions, locations, compensation details, and active status flags.
- **`JobApplication`:** Links `JobSeeker` and `Job` with resume file uploads, status tracking, and a database-level `UniqueConstraint` preventing duplicate applications.

---

