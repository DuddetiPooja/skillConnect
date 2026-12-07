# SkillConnect

## Overview

SkillConnect is a web-based freelancing platform developed using Django, Python, HTML, CSS, JavaScript, and MySQL. The platform connects freelancers and recruiters by allowing recruiters to post jobs and freelancers to apply for relevant opportunities.

---

## Features

### Freelancer
- User Registration and Login
- Profile Management
- Upload Profile Picture
- Browse Available Jobs
- Apply for Jobs
- Track Application Status
- Freelancer Dashboard

### Recruiter
- Recruiter Registration and Login
- Create Job Posts
- Edit Job Posts
- Delete Job Posts
- View Job Applicants
- Manage Job Listings
- Recruiter Dashboard

### Admin
- Manage Users
- Manage Jobs
- Access Django Admin Panel
- Monitor Platform Activities

---

## Technology Stack

### Frontend
- HTML5
- CSS3
- JavaScript

### Backend
- Python
- Django

### Database
- MySQL (Local Development)
- PostgreSQL (Production Deployment)

### Deployment
- Render

---

## Project Modules

- Authentication Module
- Profile Management Module
- Job Management Module
- Application Management Module
- Recommendation Module
- Recruiter Module
- Freelancer Module
- Admin Module

---

## Installation

### Clone the Repository

```bash
git clone <repository-url>
cd SkillConnect
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Apply Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### Create Superuser

```bash
python manage.py createsuperuser
```

### Run the Server

```bash
python manage.py runserver
```

---

## Workflow

1. User registers as Freelancer or Recruiter.
2. Recruiter posts job opportunities.
3. Freelancer browses available jobs.
4. Freelancer applies for matching jobs.
5. Recruiter reviews applications.
6. Admin manages users and platform activities.

---

## Key Features

- Role-Based Authentication
- Job Posting and Management
- Job Application System
- Profile Picture Upload
- Recruiter Dashboard
- Freelancer Dashboard
- Admin Dashboard
- Responsive User Interface

---

## Future Enhancements

- AI-Based Job Recommendations
- Resume Screening
- Real-Time Chat System
- Email Notifications
- Interview Scheduling
- Payment Integration

---

## Deployment

The project is deployed on Render using PostgreSQL.

Project URL:
https://skillconnect-c01m.onrender.com

---

## Developer

**Pooja Duddeti**

---

## Project Objective

The main objective of SkillConnect is to provide a platform where recruiters can post job opportunities and freelancers can find suitable work based on their skills, making the hiring process efficient and user-friendly.

---

## Interview Summary

SkillConnect is a Django-based freelancing platform that connects recruiters and freelancers. Recruiters can post and manage jobs, while freelancers can browse opportunities and apply for suitable positions. The application includes authentication, dashboards, profile management, job applications, and database integration.