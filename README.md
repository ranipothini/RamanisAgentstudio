# Ramani's Agent's Studio — Streamlit Landing Page

A responsive, business-friendly Agentic AI landing page built with Streamlit. It uses a navy, teal and electric-blue palette and includes locally stored sample business photography.

## Project structure

```text
ramanis_agents_studio/
├── app.py
├── requirements.txt
├── README.md
└── assets/
    ├── hero_business.jpg
    ├── hotel.jpg
    ├── restaurant.jpg
    ├── jewellery.jpg
    ├── bakery.jpg
    └── small_business.jpg
```

## Run locally

Python 3.10 or newer is recommended.

```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS / Linux:
source .venv/bin/activate

pip install -r requirements.txt
streamlit run app.py
```

## Deploy with GitHub + Streamlit Community Cloud

1. Create a new GitHub repository.
2. Upload `app.py`, `requirements.txt`, `README.md`, and the complete `assets/` folder.
3. Open Streamlit Community Cloud and connect the GitHub repository.
4. Set the app entry point to `app.py` and deploy.

Keep the folder structure unchanged so the local image paths continue to work.

## Before publishing

- Replace `hello@example.com` in `app.py` with your official business email address. It appears in both the email link and enquiry form.
- Update the service descriptions, industry examples, and FAQs to match the services you actually offer.
- Add your real social links and business contact details if required.
- The contact form prepares an email in the visitor's email app; it does not store or send submissions to a database. For automatic lead capture, connect a form backend or CRM before launch.

## Design notes

- Deep navy communicates trust and professionalism.
- Teal communicates clarity, progress and action.
- Electric blue adds a modern technology accent.
- Light backgrounds and restrained gradients keep the content readable for non-technical business owners.

The included photos are AI-generated sample visuals packaged locally for the demo. Replace them with your own licensed business photography before commercial use if you prefer real commissioned photography.
