# CS50 Geo Guess
#### Video Demo: [<YOUTUBE_VIDEO_URL>](https://www.youtube.com/watch?v=XWewLqnYKN8)
#### Description:

**CS50 Geo Guess** is a lightweight, full-stack web application inspired by GeoGuessr, built as my final project for Harvard's CS50x (2026). The game challenges players to identify real-world locations from photographs: each round displays a photo above an interactive world map, lets the player toggle between satellite imagery and a street map, place a pin where they think the photo was taken, and submit their guess to receive a distance-based score and visual comparison map.

Live deployment: https://cs50-final-project-x8jt.onrender.com/

## Features

- **Interactive Map Guessing**: Built with Leaflet.js, allowing smooth zooming, panning (with world bounds locked to prevent infinite horizontal wrapping), and pin placement directly on the map.
- **Map Layer Toggle**: Players can switch seamlessly between **Satellite** imagery (Esri World Imagery) and **Street Map** (OpenStreetMap) tiles depending on how they prefer to deduce geography.
- **Accurate Distance & Scoring**: Computes great-circle distance in kilometers between the player's guessed coordinates and the actual location using the Haversine formula, then converts that distance into a numerical score.
- **Visual Result Comparison**: Displays both the player's guess (red marker) and the actual location (green marker) connected by a dashed polyline, automatically zooming the map to fit both points clearly.
- **Coordinate Breakdown**: Shows the exact latitude/longitude of the guess, the actual coordinates, and the signed differences (`Δlat`, `Δlng`).
- **Cloud-Backed Deployment**: Connected to a managed PostgreSQL database on Neon and hosted publicly on Render using Gunicorn.

## Tech Stack

- **Backend**: Python, Flask, Gunicorn
- **Database**: PostgreSQL (hosted on Neon)
- **Frontend**: HTML5 (Jinja2 templates), Tailwind CSS (CDN), Vanilla JavaScript, Leaflet.js
- **Hosting & Version Control**: GitHub, Render (Web Service)

## Project Structure and File Explanations

- `app.py`: The core Flask application. It handles database connectivity to PostgreSQL using environment variables (`DATABASE_URL`), serves the main challenge route (`/`) by fetching a location record from the database, processes user guesses on the `/guess` POST route, computes the great-circle distance via the Haversine formula and the corresponding score, and renders the result page with all comparison data.
- `templates/layout.html`: The base Jinja2 template shared across pages. It defines the HTML document structure, loads Tailwind CSS with a custom color palette (`ink`, `sea`, `sand`, `amber`), includes the responsive navigation header, and links the custom stylesheet.
- `templates/index.html`: The Step 1 gameplay page. It renders the challenge photograph above the interactive Leaflet map, provides the Satellite / Street Map toggle buttons, captures click coordinates into hidden form fields, updates the displayed coordinate readout, and enables the Submit Guess button only after a pin is placed.
- `templates/result.html`: The Step 2 feedback page. It displays the answer title, calculated score, distance error in kilometers, side-by-side coordinate cards, latitude/longitude deltas, and a result map plotting the guess marker, actual marker, and dashed connecting line with automatic `fitBounds` framing.
- `static/css/app.css`: Custom CSS rules complementing Tailwind utility classes, primarily ensuring consistent height and responsive layout sizing for the Leaflet map containers (`#map` and `.map--result`).
- `static/images/`: Directory containing the location photographs served by Flask's static handler.
- `requirements.txt`: Lists the Python dependencies required for local execution and Render builds (including Flask, Gunicorn, and the PostgreSQL driver).
- `Procfile`: Defines the production startup command (`web: gunicorn app:app`) used by Render to run the WSGI server.
- `.gitignore`: Excludes local-only and sensitive files such as `.venv/` and `.env` so that virtual environments and database credentials are never committed to GitHub.

## Design Choices

1. **Satellite and Street Map Toggle**: Different players rely on different geographical clues—some look at terrain, coastlines, and vegetation on satellite imagery, while others read borders, road networks, and city names on street maps. Offering a client-side toggle lets players switch freely without reloading the page or losing their session state.
2. **PostgreSQL (Neon) Over Local SQLite**: While SQLite is convenient for local development and CS50 problem sets, free-tier PaaS deployments like Render use ephemeral filesystems that can reset on redeployment. Moving the database to Neon PostgreSQL ensures reliable persistence across deployments while cleanly separating credentials via environment variables.
3. **Locking Map Bounds (`noWrap` and `maxBounds`)**: By default, web maps repeat infinitely horizontally, which can create confusing coordinates outside `[-180, 180]` or misleading distance lines. Restricting the map bounds keeps gameplay predictable and prevents edge-case bugs in coordinate capture.
4. **Haversine Formula for Scoring**: Calculating Euclidean distance on latitude and longitude fails badly near the poles and across long distances due to Earth's curvature. Using the Haversine formula provides an accurate great-circle distance in kilometers for any two points on the globe.
5. **Tailwind CSS CDN and Minimal Frontend Dependencies**: Keeping the frontend free of a heavy Node.js build step made iteration fast, simplified deployment to Render, and kept the codebase approachable while still producing a clean, mobile-friendly interface.

## How to Run Locally

1. Clone the repository and enter the project folder.
2. Create and activate a Python virtual environment, then install dependencies: `pip install -r requirements.txt`
3. Set the `DATABASE_URL` environment variable to your PostgreSQL connection string (e.g., via a local `.env` file).
4. Start the Flask development server: `flask run`
5. Open `http://127.0.0.1:5000` in your browser.

## AI Assistance

In accordance with CS50x Final Project guidelines, Gemini was used as an auxiliary tool for English UI copy localization and Tailwind CSS layout refinement in the Jinja2 templates (cited in template comments), as well as for guidance on Git/Render deployment workflows and README drafting. All core architecture, application logic, database integration, and final implementation decisions are my own.
