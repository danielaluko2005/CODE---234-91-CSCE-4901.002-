# DOME ALERT — Network IoT Detection

**University of North Texas | CSCE 4901 Capstone | Fall 2026 Semester Summary**

DOME ALERT is a capstone project focused on monitoring smart-home and IoT network activity, recording network events, and developing a user-friendly interface for reviewing activity and potential security concerns.

The team is working toward a **Network IoT Detection mobile application**. The current implementation includes an HTML, CSS, and JavaScript frontend prototype integrated with a Python/FastAPI backend for local API testing.

The project remains under development, with initial frontend features, backend components, automated testing, and frontend-backend API integration completed during Fall 2026.

---

## Project Overview

DOME ALERT aims to help users monitor connected IoT devices, review network activity, and identify potentially suspicious behavior.

The system is designed to collect network-event information, process activity records, store event history, and present monitoring information through an accessible interface.

The long-term goal is to provide a mobile application that supports IoT network visibility and security monitoring.

### Project Objectives

- Monitor network activity from authorized IoT devices.
- Display monitoring status and connected-device information.
- Record and display network events.
- Provide searchable event history and detailed network metadata.
- Identify unusual or suspicious network behavior.
- Integrate frontend and backend components.
- Evaluate network monitoring and security detection in a controlled environment.
- Extend the current prototype into a mobile application.

---

## Team Members and Contributions

DOME ALERT is developed by a four-member capstone team. The following contributions reflect the team's implementation work and GitHub commit history during Fall 2026.

| Team Member | Primary Responsibility | Contributions |
| --- | --- | --- |
| **Tanya Vankayalapati** | Feature 1 — Home Monitoring Dashboard and Frontend Integration | Developed the Home Dashboard frontend, monitoring indicators, dynamic metrics, recent activity display, responsive interface, API integration components, and automated frontend tests. Also completed frontend-backend integration, resolved merge conflicts, configured API connectivity, and verified successful communication with FastAPI. |
| **Anirudh** | Feature 2 — Network Events and History | Developed the Network Events interface, event history display, search and filtering, detailed event inspection, structured event tables, styling, and navigation between application pages. |
| **Daniel Aluko** | Network Monitoring Backend and API Development | Developed the FastAPI network-monitoring backend, packet capture and parsing components, monitoring API routes, event processing, SQLite database integration, and backend unit tests. Also contributed to repository setup and documentation. |
| **Edidiong (Didi) Gabriel** | Feature 1 Backend — Device Monitoring and Simulation | Developed and maintained Python device-monitoring and simulation components, Feature 1 backend functionality, device initialization and monitoring logic, and backend code improvements. |

### Individual Development Contributions

#### Tanya Vankayalapati — Home Dashboard and Frontend Integration

**Home Dashboard Development**

- Developed the Home Monitoring Dashboard using HTML, CSS, and JavaScript.
- Implemented monitoring status and backend connection indicators.
- Added connected-device and network-event metrics.
- Developed the recent network activity display.
- Added network-event details, timestamps, and metadata presentation.
- Improved responsive styling, accessibility, and dashboard usability.
- Implemented loading, empty, and error states.
- Added retry functionality and safe event-data rendering.

**Sprint 2 and Sprint 3 Improvements**

- Developed frontend event normalization and validation utilities.
- Implemented event sorting, duplicate handling, and summary calculations.
- Created API configuration and request-handling components.
- Added Demo Data, Mock API, and Live Backend options.
- Implemented manual refresh and optional automatic refresh.
- Added request timeouts, cancellation, and error handling.
- Implemented last successful refresh timestamp display.
- Added 18 Sprint 2 browser regression tests.
- Added 21 Sprint 3 browser regression checks.
- Added 11 Sprint 3 Node.js tests for event processing and simulated API integration.

**Frontend-Backend Integration**

- Integrated the latest frontend and backend changes.
- Resolved Git merge conflicts during the integration process.
- Configured CORS for local frontend-backend communication.
- Updated frontend API endpoint configuration.
- Connected the Home Dashboard to the FastAPI backend.
- Set up and ran the integrated backend in the local development environment.
- Executed backend unit tests and verified successful API responses.
- Completed and merged the frontend-backend integration through Pull Request #3.

#### Anirudh — Network Events and History

- Developed the Network Events page using HTML, CSS, and JavaScript.
- Implemented the network event history interface.
- Added structured event tables and event cards.
- Implemented event search functionality.
- Added protocol, event-type, and activity-status filtering.
- Developed individual event inspection and metadata display.
- Added source IP, destination IP, port, protocol, and timestamp information.
- Implemented navigation between the Home Dashboard and Events page.
- Updated interface branding to match DOME ALERT.
- Prepared the Events page to process backend event records.

#### Daniel Aluko — Network Monitoring Backend and API Development

**FastAPI Backend**

- Developed the network monitoring backend application using Python and FastAPI.
- Implemented the backend application structure and server entry point.
- Created API endpoints for monitoring operations and event retrieval.
- Added monitoring start, stop, and status operations.
- Implemented backend event recording and retrieval functionality.

**Network Monitoring and Data Processing**

- Developed packet capture components using Scapy.
- Implemented network packet parsing.
- Added network activity classification utilities.
- Developed monitoring and event-processing services.
- Added source and destination network metadata processing.

**Database and Testing**

- Implemented database configuration and initialization.
- Added SQLite-based event storage.
- Created database models and event schemas.
- Developed backend tests for packet parsing, activity classification, and event services.
- Added backend setup instructions and API documentation.

**Repository Contributions**

- Established the initial GitHub repository.
- Contributed to project documentation and backend organization.
- Integrated backend implementation updates through GitHub branches.

#### Edidiong (Didi) Gabriel — Feature 1 Backend Device Monitoring

- Developed Python backend components for Feature 1 device monitoring and simulation.
- Implemented and updated device-related functionality in `backend/feature1.py`.
- Developed and maintained additional Feature 1 backend logic in `backend/feature1main.py`.
- Worked on device initialization and monitoring behavior.
- Updated backend logic through multiple development iterations.
- Refactored variable names and improved code consistency.
- Contributed backend updates and maintenance through the shared repository.

### Team Collaboration

The team developed DOME ALERT across multiple frontend and backend branches during Fall 2026.

The Home Dashboard and Network Events interfaces were developed alongside the Python backend components. During Sprint 3, the latest frontend and backend changes were integrated, allowing the Home Dashboard to communicate with the FastAPI event API.

**Frontend-Backend Integration Pull Request:**

https://github.com/danielaluko2005/CODE---234-91-CSCE-4901.002-/pull/3

Individual contributions are documented using the repository's development history. Integration work does not change the original authorship of existing frontend or backend components.

---

## Technology Stack

### Frontend

- HTML5
- CSS3
- JavaScript
- Visual Studio Code
- Live Server

The current frontend is a browser-based prototype. Android/mobile application development remains a future project phase.

### Backend

- Python
- FastAPI
- Uvicorn
- SQLAlchemy

### Network Monitoring

- Scapy
- Network packet parsing components
- Monitoring services
- Event-processing utilities

### Database

- SQLite

### Testing and Collaboration

- Pytest
- JavaScript browser tests
- Node.js test runner
- Git
- GitHub

React, TypeScript, PostgreSQL, Docker, and machine-learning technologies appeared in the initial project proposal but are not confirmed components of the current working implementation.

---

## System Architecture

The intended network monitoring architecture is:

```text
           IoT / Smart Home Devices
                      |
                      v
              Network Monitoring
                      |
                      v
             Packet Data Processing
                      |
                      v
              FastAPI Backend
                      |
                      v
             Network Event Storage
                      |
                      v
               REST API Routes
                      |
                      v
                DOME ALERT
             Frontend Application
                      |
              -----------------
              |               |
              v               v
       Home Dashboard    Network Events
```

The frontend-to-backend API connection has been verified locally.

The complete network capture, event classification, and device-discovery pipeline requires further testing.

---

## Fall 2026 Development Progress

### Sprint 1 — Initial Development

Sprint 1 focused on initial project development and frontend implementation.

Completed work included:

- Setting up the shared GitHub repository.
- Creating the initial Home Dashboard interface.
- Developing the dashboard's HTML structure.
- Implementing initial CSS styling.
- Adding monitoring information and network activity demonstrations.
- Establishing the foundation for frontend and backend development.

### Sprint 2 — Dashboard Improvements and Events Page

Sprint 2 focused on improving frontend functionality and developing the network-event interface.

**Home Dashboard improvements:**

- Dynamic device and event counts.
- Recent network activity display.
- Event timestamps.
- Responsive frontend styling.
- Accessibility improvements.
- Loading and error states.
- Empty-state handling.
- Retry functionality.
- Safe rendering of network-event information.

**Network Events page:**

- Network event history interface.
- Event details and metadata.
- Search and filtering controls.
- Protocol and activity-status filtering.
- Event cards and data tables.
- Navigation between application pages.

**Testing:**

- Added 18 browser-based dashboard regression tests.

### Sprint 3 — API Integration and Testing

Sprint 3 focused on preparing the frontend to process backend data and completing the initial frontend-backend integration.

**Frontend API development:**

- Created an API client for network events.
- Added configurable backend endpoint paths.
- Implemented event normalization.
- Supported alternative backend field names.
- Added timestamp validation.
- Implemented event sorting and duplicate removal.
- Added event filtering and summary calculations.
- Implemented HTTP error handling and request timeouts.

**Dashboard functionality:**

- Added Demo Data, Mock API, and Live Backend options.
- Implemented manual data refresh.
- Added optional automatic refresh every 15 seconds.
- Implemented automatic refresh suspension when the browser tab is hidden.
- Added last successful refresh timestamp.
- Improved error recovery and retry behavior.
- Distinguished API connection status from actual network scanning.

**Frontend testing:**

- Added 21 Sprint 3 browser regression checks.
- Added 11 Node.js tests for event processing and simulated API integration.

**Backend development and integration:**

- Integrated the backend code with the latest frontend changes.
- Resolved Git merge conflicts.
- Configured CORS for local frontend-backend communication.
- Updated frontend API configuration.
- Connected the Home Dashboard to the FastAPI backend.
- Started the backend successfully in the local development environment.
- Executed backend unit tests.
- Verified successful API communication through the Home Dashboard.

The backend unit test execution produced:

```text
9 passed, 1 warning
```

The Home Dashboard successfully received an API response and displayed:

```text
Monitoring Status: Live Monitoring

Received 0 events from the backend API.

Backend Connection: Connected

Network Events: 0

Network Scan: Not verified
```

This confirms successful frontend-to-backend API communication.

Zero recorded events means the API did not return any stored network activity during that test. Actual network packet capture and device discovery were not verified.

### Sprint 3 Integration Pull Request

The integration work was merged into the main repository through:

**Pull Request #3 — Feature/final integration**

https://github.com/danielaluko2005/CODE---234-91-CSCE-4901.002-/pull/3

The pull request included backend integration, merge synchronization, and frontend-backend connectivity changes.

---

## Current Implemented Features

### Feature 1 — Home Monitoring Dashboard

The Home Dashboard includes:

- Monitoring status display.
- Backend connection indicator.
- Connected-device count.
- Network-event count.
- Recent network activity.
- Event metadata display.
- Demo data mode.
- Mock API mode.
- Live Backend mode.
- Manual data refresh.
- Optional automatic refresh.
- Loading, empty, and error handling.
- Navigation to the Network Events page.

### Feature 2 — Network Events

The Network Events interface includes:

- Network event history.
- Detailed network-event table.
- Source IP and destination IP display.
- Network protocol and port information.
- Event activity and timestamps.
- Search by device, IP, port, or activity.
- Protocol filtering.
- Event-type filtering.
- Activity-status filtering.
- Reset Filters functionality.
- Individual event inspection.
- Navigation to the Home Dashboard.

The interface has been implemented, while full verification against populated live backend event records remains future work.

### Backend API

The integrated backend includes:

- FastAPI application.
- Network monitoring routes.
- Network event routes.
- Database initialization.
- Event storage and retrieval components.
- Packet-processing components.
- Monitoring services.
- Backend unit tests.

The backend can be started locally and responds to API requests.

---

## Testing

### Sprint 2 Frontend Tests

Location:

`frontend/tests/index.html`

Contains 18 browser-based regression checks covering Home Dashboard functionality.

### Sprint 3 Browser Tests

Location:

`frontend/sprint3/tests/index.html`

Contains 21 browser tests for frontend event handling, processing, and integration-related behavior.

### Sprint 3 Node.js Tests

Run from the repository root:

```bash
node --test frontend/sprint3/tests/event-tools.test.mjs frontend/sprint3/tests/api-integration.test.mjs
```

The available Node.js tests cover event processing and simulated API responses.

### Backend Tests

Run from:

`backend/network-monitor`

```powershell
.\.venv\Scripts\python.exe -m pytest -q
```

Local backend test result:

```text
9 passed, 1 warning
```

### Integration Testing

The following integration behavior was verified locally:

- FastAPI application startup.
- Backend API accessibility.
- Home Dashboard requests to the backend.
- Successful event API response handling.
- Dashboard backend connection indicator.
- Empty event-data handling.

The verification did not establish live packet capture or complete threat-detection functionality.

---

## Running the Project Locally

### Step 1 — Clone the Repository

```bash
git clone https://github.com/danielaluko2005/CODE---234-91-CSCE-4901.002-.git
```

Open the downloaded project in Visual Studio Code.

### Step 2 — Start the Backend

Open PowerShell in the repository root:

```powershell
cd backend/network-monitor
py -3 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe run.py
```

Keep this terminal running.

The backend should start at:

`http://127.0.0.1:8000`

### Step 3 — Verify Backend Endpoints

Open these URLs in your browser:

**Health endpoint**

`http://127.0.0.1:8000/health`

**Network events endpoint**

`http://127.0.0.1:8000/api/events`

**Monitoring status endpoint**

`http://127.0.0.1:8000/api/monitor/status`

A successful event response may contain an empty array if no network events are stored.

### Step 4 — Open the Frontend

In Visual Studio Code:

1. Open `frontend/space.html`.
2. Select **Open with Live Server**.
3. Open the DOME ALERT Home Dashboard.
4. Locate the Sprint 3 Data Connection section.
5. Select **Live backend (when ready)**.
6. Click **Refresh data**.

When the backend is available, the dashboard should receive a response from the API.

### Step 5 — Open the Events Page

Open:

`frontend/events.html`

The Events page includes a separate backend-mode configuration in `frontend/events.js`.

Its search, filtering, event inspection, and live-data functionality should be verified using populated event records.

---

## End-of-Semester Project Status

| Component | Status |
| --- | --- |
| Home Monitoring Dashboard | Implemented |
| Network Events page | Implemented |
| Frontend API integration components | Implemented |
| FastAPI backend | Integrated into repository |
| Backend unit testing | 9 tests passed |
| Home Dashboard to backend API connection | Successfully verified |
| Live event data collection | Not yet verified |
| Actual IoT device scanning | Not yet verified |
| Full threat detection | Future development and testing |
| Android/mobile application | Planned for next phase |

The main achievement of Sprint 3 was establishing a successful connection between the frontend Home Dashboard and the FastAPI backend.

---

## Next Semester — Planned Work

The next development phase will focus on completing the remaining integration and monitoring functionality.

Key priorities include:

- Verify network packet capture in an authorized testing environment.
- Configure any required packet-capture drivers and permissions.
- Collect and store representative network events.
- Verify accurate event information from connected devices.
- Complete end-to-end Events page testing.
- Improve event classification and device identification.
- Validate suspicious activity detection.
- Continue mobile application development.
- Integrate remaining frontend and backend functionality.
- Conduct full system testing and prepare the final capstone demonstration.

---

## Security and Ethical Considerations

DOME ALERT is developed for educational and research purposes.

All network monitoring and security testing must be performed on authorized devices and networks.

The project will:

- Use controlled testing environments.
- Avoid unauthorized monitoring or scanning.
- Protect collected network and device information.
- Avoid disrupting university or production networks.
- Document testing procedures and limitations.
- Follow responsible cybersecurity development practices.

---

## Semester Summary

During Fall 2026, the DOME ALERT team completed substantial frontend development, backend implementation, testing infrastructure, and initial system integration.

The Home Monitoring Dashboard and Network Events interfaces were implemented, and the frontend was prepared to process backend event responses.

The team also integrated a FastAPI backend, and the Home Dashboard successfully communicated with the backend through the network events API.

This establishes a foundation for the next semester, when development will focus on real network monitoring, complete event integration, threat detection, and the planned mobile application.

**Fall 2026 Status: Sprint 1–3 development completed with initial frontend-backend API integration verified.**

**Project: DOME ALERT — Network IoT Detection**

**Course: CSCE 4901 — University of North Texas**
