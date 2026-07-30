# Flipkart Mobiles EDA Dashboard

## Files
- `app.py` — Streamlit app
- `requirements.txt` — deps
- `flipkart_mobiles_portfolio_dataset.csv` — data (must sit next to app.py)

## Run local
```
pip install -r requirements.txt
streamlit run app.py
```

## Deploy on Streamlit Community Cloud
1. Push these 3 files to a GitHub repo (same folder, root level).
2. Go to share.streamlit.io → New app → pick repo → main file path: `app.py`.
3. Deploy. Done.

## Notes
- Data load cached via `@st.cache_data` — fast reruns.
- Sidebar filters: Brand, Price range, RAM.
- Tabs: Ratings / Pricing / Hardware Specs / Correlations.
