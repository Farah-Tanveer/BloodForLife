Blood for Life (Django)

Setup (run inside this folder):
  pip install django
  python manage.py makemigrations donors
  python manage.py migrate
  python manage.py seed_demo          (adds demo areas, hospitals, donors)
  python manage.py createsuperuser    (for /admin)
  python manage.py runserver

Demo flow:
  1. Open / and click "I need blood", post an A+ request at Mayo Hospital.
  2. You land on a private manage page. See which donors were contacted (wave 1).
  3. Open a contacted donor's page (/donor/<id>/ ), click "I can donate".
  4. Refresh the manage page: donor phone appears. Click "Blood received" to close.

Where the logic lives: donors/matching.py (all the matching rules, about 60 lines).
