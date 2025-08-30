# ZTNA Simulation & Policy Enforcement System

## Project Overview
The Zero Trust Network Architecture (ZTNA) Simulation & Policy Enforcement System is designed to provide a comprehensive solution for managing network security through simulation and policy enforcement. This project integrates EVE-NG for network simulation, FortiSphere for policy enforcement, and features an admin dashboard for security management.

## Core Components
- **EVE-NG Controller**: A Python module that utilizes the EVE-NG REST API to manage network devices programmatically.
- **FortiSphere Integration**: Middleware for policy enforcement with capabilities for device termination.
- **Admin Dashboard**: A React-based user interface for managing security policies and monitoring network activity.
- **Authentication System**: Implements JWT and Multi-Factor Authentication (MFA) for secure access.

## Features
- Live network topology visualization
- Real-time policy enforcement
- Browser version detection and enforcement
- Automated device quarantine/termination
- Activity logging and alerting
- MFA with time-based one-time passwords

## Technical Specifications
### Backend
- **Framework**: Flask (Python 3.9+)
- **Database**: PostgreSQL
- **Communication**: RESTful API with WebSocket for real-time updates
- **Middleware**: For EVE-NG and FortiSphere integration

### Frontend
- **Framework**: React 18+
- **State Management**: Redux
- **Styling**: Tailwind CSS
- **Visualization**: D3.js or react-flow for network visualization

## Database Schema
- **Users**: For authentication and role-based access
- **Policies**: For security rules and enforcement settings
- **Devices**: For tracking network endpoints
- **ActivityLog**: For security events and admin actions

## Implementation Order
1. Set up base Flask application with authentication
2. Implement EVE-NG API client for network control
3. Create FortiSphere integration module
4. Develop core policy enforcement engine
5. Build minimally viable admin dashboard
6. Implement real-time monitoring and alerting
7. Add browser version detection and enforcement
8. Create basic documentation

## API Endpoints
- `POST /api/auth/login`
- `POST /api/auth/verify-mfa`
- `GET /api/devices`
- `POST /api/devices/terminate`
- `GET /api/topology`
- `GET/POST /api/policies`
- `POST /api/policies/enforce`
- `GET /api/logs`

## Deliverables
- Functioning Flask application with Docker configuration
- React frontend with authentication and dashboard
- Database migration scripts
- Basic documentation for setup and usage
- Test script to validate core functionality

## Testing Focus
- Authentication flow with MFA
- Policy creation and enforcement
- Device termination based on policy violation
- Real-time updates of network changes

## Technical Constraints
- Use PostgreSQL for production; SQLite is acceptable for demo purposes
- Implement proper error handling and logging
- Focus on core functionality over UI polish
- Use environment variables for all sensitive configurations

## Getting Started
1. Clone the repository.
2. Set up the backend and frontend environments as per the provided Docker configurations.
3. Run the application using Docker Compose.
4. Access the admin dashboard to manage network security policies and monitor activity.

## License
This project is licensed under the MIT License. See the LICENSE file for more details.