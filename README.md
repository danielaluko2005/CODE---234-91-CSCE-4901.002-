
## Team Members and Contributions

DOME ALERT is developed by a four-member capstone team at the University of North Texas. Development responsibilities and contributions are documented below based on the team's GitHub commits, implemented files, and integration work during Fall 2026.

| Team Member | Primary Responsibility | Development Contributions |
| --- | --- | --- |
| **Tanya Vankayalapati** | Feature 1 — Home Monitoring Dashboard and Frontend Integration | Developed the Home Dashboard interface, monitoring status indicators, dynamic metrics, recent activity display, frontend data processing, API integration components, refresh functionality, automated frontend tests, and final frontend-backend integration. |
| **Anirudh** | Feature 2 — Network Events and History | Developed the Network Events interface, event history presentation, event detail inspection, protocol and activity filtering, search functionality, event tables, responsive styling, and navigation between application pages. |
| **Daniel Aluko** | Network Monitoring Backend and API Development | Developed the Python/FastAPI network monitoring backend, packet capture and parsing components, monitoring API endpoints, event recording and retrieval, database models, event-processing services, and backend unit tests. Also contributed to repository setup and project documentation. |
| **Edidiong (Didi) Gabriel** | Feature 1 Backend — Device Monitoring and Simulation | Developed and maintained Python device-monitoring and simulation components, implemented Feature 1 backend functionality, updated device initialization and monitoring logic, and refactored backend code for consistency and maintainability. |

### Individual Development Contributions

#### Tanya Vankayalapati — Home Dashboard and Frontend Integration

**Frontend Development**

- Developed the Home Monitoring Dashboard using HTML, CSS, and JavaScript.
- Implemented monitoring status and backend connection indicators.
- Added connected-device and network-event metrics.
- Developed recent network activity display and event metadata presentation.
- Improved responsive styling, accessibility, and overall dashboard usability.
- Implemented loading, empty, and error states.
- Added retry functionality and safe rendering of network-event information.

**Sprint 2 and Sprint 3 Development**

- Developed frontend event normalization and validation utilities.
- Implemented event sorting, duplicate handling, and summary calculations.
- Created API configuration and request-handling components.
- Added Demo Data, Mock API, and Live Backend modes.
- Implemented manual refresh and optional automatic refresh.
- Added request timeouts, cancellation, and error handling.
- Implemented last successful refresh timestamp display.
- Added frontend regression and integration-oriented tests.

**Frontend-Backend Integration**

- Integrated the latest frontend changes with the backend implementation.
- Resolved Git merge conflicts during the integration process.
- Configured CORS for local frontend-backend communication.
- Updated frontend API endpoint configuration.
- Connected the Home Dashboard to the FastAPI backend.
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
- Prepared the Events page to work with backend event records.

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

### Collaboration and Integration

The team's work was developed across frontend and backend branches before being brought together through GitHub.

Tanya worked on integrating the Home Dashboard with Daniel's FastAPI backend while preserving the team's existing backend development. The integration included resolving Git conflicts, updating endpoint configuration, enabling frontend requests, and verifying that the Home Dashboard could retrieve an API response.

The integration changes were merged into the main branch through:

**Pull Request #3 — Feature/final integration**

https://github.com/danielaluko2005/CODE---234-91-CSCE-4901.002-/pull/3

The team will continue collaborating on live network capture, event verification, threat detection, and mobile application development during the next semester.

Individual contributions are based on the repository's recorded development history. Shared integration work does not change the original authorship of backend or frontend components.
