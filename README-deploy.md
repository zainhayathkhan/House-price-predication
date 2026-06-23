# House Price Prediction — App Deployment

This branch adds a minimal Flask application and deployment artifacts so you can deploy the app and get a public URL to include on your resume.

What I added
- app.py — Flask app with `/` and `/predict` endpoints. It will load `house_model.pkl` if present; otherwise it falls back to a simple heuristic so the app still works.
- templates/index.html — The front-end UI (form + async fetch) moved into a Flask template.
- requirements.txt — Python dependencies.
- Dockerfile & Procfile — for containerized deployment or simple PaaS deploys.

How to get a live URL (pick one)

Option A — Deploy to Render (recommended for quick public link)
1. Create a free account at https://render.com and connect your GitHub account.
2. Create a new Web Service and choose this repository and the `app-deploy` branch.
3. Set the build command to: `pip install -r requirements.txt`
   Start command: `gunicorn app:app --bind 0.0.0.0:$PORT`
4. If you have a trained `house_model.pkl`, add it to the repository or use Render's file storage / secrets to provide it.
5. After deploy, Render gives you a public URL (paste that on your resume).

Option B — Deploy to Railway / Fly / Heroku
- These platforms offer quick GitHub-connected deploys as well. Use the same branch and the Procfile or Dockerfile. They will provide a public hostname to include on your resume.

Run locally
1. python -m venv venv
2. pip install -r requirements.txt
3. python app.py
4. Visit http://localhost:5000

Notes
- For production, serialize and serve a full sklearn Pipeline (preprocessing + model) so categorical columns and one-hot encodings match training.
- Add server-side validation and rate-limiting if you plan to publish the endpoint.

If you'd like, I can continue and:
- Create a GitHub Actions workflow that builds a Docker image and pushes it to a registry.
- Help you connect the repo to Render/Railway and finish the deploy so you get the final URL.
- Add a sample `house_model.pkl` (if you provide it) and finalize the app behavior.
