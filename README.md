Smart Task Analyzer – Full Solution

A complete end-to-end system for analyzing task dependencies, detecting circular references, generating dependency graphs, and computing task priority scores using a weighted scoring algorithm.
Includes a Django backend, interactive JavaScript frontend, and automated unit tests.

 1. Running the Application Locally

Backend Setup (Python 3.8+ & Django 4+)
cd backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver


Backend runs at:

http://127.0.0.1:8000/

Frontend Setup

Simply open:

frontend/index.html


in any browser (Chrome recommended).

2. Algorithm Explanation (Scoring + Cycle Detection)

Task Priority Scoring

Each task receives a priority score based on:

Factor	                Description	                            Weight
Deadline proximity	    Earlier deadlines = higher score	      0.4
Estimated effort	      Lower effort = slightly higher score	  0.2
Category importance   	Admin > Work > Personal	                0.2
Dependency influence   	Tasks blocking others get boosted	      0.2

Formula:

score = (deadline_score * 0.4)
      + (effort_score * 0.2)
      + (category_score * 0.2)
      + (dependency_score * 0.2)

Cycle Detection

Dependency cycles are detected using DFS:
   Maintain visited set + recursion stack
   When a node re-appears in the stack → cycle found
   All cycles are returned with full path traces
Used to prevent invalid execution ordering.

3. Frontend Features
Paste JSON input directly
Visual dependency graph (DAG)
Cycle visualization (highlighted nodes)
Sorted priority table
Smooth modern UI (CSS + JS)
Error handling for malformed JSON

4. Design Decisions

Why Django?
Stable, widely supported backend
Built-in routing & serialization through Django REST Framework patterns
Easy deployment or API scaling if needed

Why a Separate Frontend?
Allows interactive visualization
Clean separation of concerns
No CORS issues when running locally

Why DFS for cycle detection?
Lightweight
Works perfectly for adjacency-list graphs
Detects all cycles, not just boolean "has cycle"

Why a weighted scoring system?
Produces realistic priority suggestions
Business-like decision factors
Easy for teams to adjust weights

5. Unit Tests

Located in:
backend/tasks/tests/test_scoring.py

Tests included:
✔ Score calculation
✔ Cycle detection
✔ Valid graph evaluation
✔ Edge cases

Run:
python manage.py test

6. Time Breakdown

Area	                            Time Spent

Backend APIs + scoring	          2.5 hrs
Cycle detection + graphs	        1 hr
Frontend UI (HTML/CSS/JS)	        2 hrs
Dependency graph visualization	  1 hr
Unit tests	                      45 mins
README + cleanup	                30 mins

Total: ~7.5 hours

7. Bonus Challenges Attempted

✔ Cycle detection
✔ Dependency graph UI
✔ Full scoring algorithm
✔ Professional README
✔ Clean project structure
✔ Unit tests (2 tests)

8. Future Improvements

Replace vanilla JS with React + D3.js for graph rendering
Add drag-and-drop task entry
Add export formats (PDF / CSV)
Deploy backend on Render & frontend on Netlify
Add authentication + user profiles
Add weight-customization UI

Notes

This app is intended for local use; production requires env variables & hardening.
Scores and algorithm are defined in tasks/scoring.py.
Graph logic lives in frontend/graph.js.
