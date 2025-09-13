# College Event Management System

## 1. Project Title
**College Event Management System**

## 2. Objective
Develop a web-based event management platform using Django that enables college administrators to create and manage events, and allows students to register and participate in them. The system will streamline the event process by digitizing event announcements, registrations, and participant management.

## 3. Problem Statement
In most colleges, event management is still handled manually or through scattered platforms such as notices, Google Forms, or word of mouth. This leads to:  
- Lack of centralized information about events.  
- Difficulty for students in tracking registrations and event updates.  
- Extra workload on organizers to manage participants manually.  

Hence, there is a need for an integrated platform that centralizes event information, registrations, and participant tracking.

## 4. Scope of the Project
The system provides two main roles:  
- **Admin (Event Organizer):** Can create, update, delete, and manage events, and track student registrations.  
- **Student (Participant):** Can view events, register, and check participation history.  

The project is designed for 4 developers, allowing clear division of responsibilities (backend, frontend, database, and reporting/notifications).

## 5. Modules / Features

### Authentication Module
- Secure login & logout for Admin and Students.  
- Separate roles with access control (Admin vs. Student).  

### Admin Module (Event Organizer)
- Add, edit, or delete events (title, description, date, venue, category).  
- Upload event posters/images.  
- View list of registered participants for each event.  
- Approve or reject registrations (optional).  

### Student Module (Participant)
- View upcoming and past events.  
- Search and filter events by category (technical, cultural, sports, etc.).  
- Register for events with a single click.  
- View participation history.  
- Receive confirmation email after registration (Django Email Backend).  

### Event Dashboard & Reports
- Admin dashboard showing upcoming events, number of registrations, and recent student activities.  
- Student dashboard showing events they have registered for.  

### Notification System (Optional Advanced Feature)
- Send email reminders to registered participants.  
- Display alerts for upcoming deadlines.  

## 6. Technology Stack
- **Frontend:** HTML5, CSS3, Bootstrap/Tailwind, JavaScript  
- **Backend:** Django  
- **Database:** SQLite/MySQL (depending on requirement)  
- **Email Integration:** Django Email Backend (SMTP)  
- **Tools:** VS Code, GitHub, Postman  

## 7. Expected Outcome
- Reduce manual effort in event announcements and registrations.  
- Provide students with a centralized platform to track college events.  
- Provide organizers with an efficient way to manage participants.  

## 8. Future Enhancements (Beyond Mini Project)
- Payment gateway integration for paid events.  
- QR-code-based attendance system.  
- Role of “Faculty Coordinator” for monitoring events.  
- Mobile app version for ease of access.  

## 9. Task Division for 4 Members
- **Member 1:** Backend Developer (Django Models, Views, Authentication, APIs for events/registrations)  
- **Member 2:** Frontend Developer (Templates, Styling, Dashboards with Bootstrap/Tailwind)  
- **Member 3:** Database & Reports (Database schema design, event/registration reports, admin dashboard analytics)  
- **Member 4:** Notifications & Enhancements (Email integration, reminders, alerts, optional advanced features)
