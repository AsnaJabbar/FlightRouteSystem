# Flight Routes System
A Django-based web application for managing airport flight routes and performing complex graph traversals to analyze network paths.
## Features
- **Route Management**: Create and manage flight paths between airports with attributes like duration, distance, and direction (Left/Right).
- **Nth Node Search (Q1)**: Find a specific airport by traversing `N` steps in a specified direction (e.g., "Left" or "Right").
- **Longest Path Scanner (Q2)**: Identify the furthest reachable airport from a starting point based on total flight duration.
- **Shortest Path Finder (Q3)**: Calculate the quickest route between any two airports using Dijkstra's algorithm.
## Tech Stack
- **Backend**: Python 3, Django 5
- **Frontend**: HTML5, CSS3 (Premium styling with extensive responsiveness)
- **Database**: SQLite (Default)
## Setup Instructions
1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd flight_system
   ```
2. **Create and activate a virtual environment (Optional but Recommended)**
   ```bash
   # Windows
   python -m venv venv
   venv\Scripts\activate
   # Mac/Linux
   python3 -m venv venv
   source venv/bin/activate
   ```
3. **Install Dependencies**
   ```bash
   pip install django
   ```
4. **Apply Migrations**
   ```bash
   python manage.py migrate
   ```
5. **Run the Server**
   ```bash
   python manage.py runserver
   ```
   Access the application at `http://127.0.0.1:8000/`.
## Usage
### 1. Adding Routes
Navigate to the "Add Route" page to define connections between airports. You must specify:
- Source and Destination Airports
- Direction (Left/Right)
- Duration (in minutes)
### 2. Using the Scanners
- **Scanner (Q1)**: valid for finding specific nodes in a binary-like structure.
- **Longest Path (Q2)**: Useful for finding the most distant connections.
- **Shortest Path (Q3)**: Useful for route optimization.
## Testing
To run the automated test suite:
```bash
python manage.py test routes
```
## Utility Scripts
- `python populate_data.py`: Populates the database with sample test data.
- `python clear_data.py`: Clears all data from the database.
- `python restore_airports.py`: Restores basic airports (A-E) without routes.
