# Single-Phase Liquid Cooling Technical Handbook (Streamlit)

The handbook is one self-contained HTML document (`handbook.html`). `app.py` serves it full-screen in Streamlit.

## Run locally
    pip install -r requirements.txt
    streamlit run app.py

## Deploy on Streamlit Community Cloud
1. Keep `app.py`, `handbook.html` and `requirements.txt` in this repository.
2. Go to share.streamlit.io, choose **Create app → Deploy a public app from GitHub**.
3. Pick this repository, branch `main`, main file `app.py`, and deploy.

To update the handbook, replace `handbook.html`; the app redeploys on push.
