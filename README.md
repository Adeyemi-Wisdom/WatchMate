 WatchMate Backend API

WatchMate is a backend REST API for a movie streaming and review platform, inspired by IMDB.  
This project allows users to register, authenticate, browse movies, submit reviews, and manage watchlists. Built with Django and Django REST Framework, it demonstrates core backend development skills, including authentication, permissions, filtering, and pagination.

Features

- User Authentication: Registration, login, and token-based authentication.
- Watchlist Management: CRUD operations for movies and watchlists.
- Stream Platforms: Add and manage movie streaming platforms.
- Reviews: Users can submit, update, and delete reviews; includes custom permissions.
- Permissions: Admin-only write access; users can only update/delete their own reviews.
- Pagination & Filtering: Efficiently browse large movie lists with pagination and ordering.
- Throttling: Protect API endpoints with rate limiting.

Tech Stack

- Backend: Python, Django, Django REST Framework
- Database: SQLite (development)
- Authentication: DRF Token Authentication
- Filtering & Pagination: Django Filters, DRF pagination
- Version Control: Git, GitHub


API Endpoints
| /watch/auth/register/ | POST | Register a new user |
| /watch /auth/logout/ | POST | Logout and delete user token |
| /watch/watchlist/ | GET/POST | List all movies / Add new movie (Admin) |
| /watch/watchlist/<id>/ | GET/PUT/DELETE | Retrieve, update, or delete a movie (Admin) |
| /watch/platform/ | GET/POST | List all streaming platforms / Add new platform (Admin) |
| /watch/platform/<id>/ | GET/PUT/DELETE | Retrieve, update, or delete a platform (Admin) |
| /watch/review/<movie_id>/ | GET/POST | List all reviews for a movie / Add new review |
| /watch/review/<review_id>/ | GET/PUT/DELETE | Retrieve, update, or delete a review (owner only) |
| /watch/reviews/?username=<username> | GET | List all reviews by a user |

Setup Instructions

1. Clone the repository
git clone https://github.com/Adeyemi-Wisdom/WatchMate.git
cd WatchMate

2. Create virtual environment and install dependencies
python -m venv menv
source menv/bin/activate   # For Linux/Mac
menv\Scripts\activate      # For Windows
pip install -r requirements.txt

3. Run migrations
python manage.py migrate

4. Run the development server
python manage.py runserver


5. Test the API
* Use Postman, cURL, or your preferred API client.
* Example: GET http://127.0.0.1:8000/watch/stream/

Testing
Run automated tests with:
python manage.py test

Project Structure
watchmate/
├─ manage.py
├─ watchmate/      # Django project settings
├─ user_app/        # User Auth 
├─ watchlist_app/   # Main app: models, views, serializers, permissions
├─ requirements.txt
├─ README.md
├─ LICENSE
└─ tests.py


Author
Adeyemi Wisdom
* GitHub: https://github.com/Adeyemi-Wisdom
* Email: wisdomadeyemi77@gmail.com

License
This project is licensed under the MIT License - see the LICENSE file for details.

Notes
* This project is for learning and portfolio purposes.
* Database is SQLite for development; can be switched to PostgreSQL for production.
* Authentication is token-based; JWT can be added for production-level projects.
