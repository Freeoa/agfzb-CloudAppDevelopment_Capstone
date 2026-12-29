# agfzb-CloudAppDevelopment_Capstone
Repository name: agfzb-CloudAppDevelopment_Capstone
Project name: Cars Dealership - Full-stack Development Capstone

## Cars Dealership

Cars Dealership is a full-stack web application for a national car retailer
in the United States. Customers can browse dealership branches in every
state, read customer reviews for each branch, register and log in, and post
their own review after buying a car. Each review is analysed for sentiment
(positive, neutral or negative) before it is shown.

## What the application does

- Lists all 50 dealership branches, with city, state, address and ZIP code.
- Filters dealerships by state, for example Kansas.
- Shows one dealership by its ID, together with its customer reviews.
- Lists the car makes and models sold (Toyota, Honda, Ford, Audi, Mazda).
- Registers and logs in users, and lets a logged-in user add a review.
- Analyses the sentiment of review text through a sentiment endpoint.
- Static About Us and Contact Us pages with the team and contact details.

## Technology

- Backend: Django (Python) with SQLite, in `server/`.
- Frontend: React components in `server/frontend/src/`, plus static
  About/Contact pages in `server/frontend/static/`.
- REST-style JSON endpoints under `/djangoapp/`, for example
  `/djangoapp/get_dealers`, `/djangoapp/dealer/15`,
  `/djangoapp/get_dealers/Kansas`, `/djangoapp/reviews/dealer/15` and
  `/djangoapp/get_cars`.

## How to run it locally

```bash
cd server
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver 127.0.0.1:8000
```

Then open http://localhost:8000/ in a browser. The About Us page is at
http://localhost:8000/static/About.html and the Contact Us page is at
http://localhost:8000/static/Contact.html .

## Repository

- GitHub repository: https://github.com/Freeoa/agfzb-CloudAppDevelopment_Capstone
- Repository name: agfzb-CloudAppDevelopment_Capstone
- Project name: Cars Dealership - Full-stack Development Capstone
