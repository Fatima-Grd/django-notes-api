# **Personal Notes API**

A Django REST Framework API for managing personal notes with user authentication.

## **Models**
- **Note**- Personal notes with title, content, and creation time
- **User**- Built-in Django authentication model

## **Features**
- User registration & JWT authentication
- Full CRUD operations for personal notes
- User-specific data access (each user sees only their notes)
- Automatic pagination (10 notes per page)
- Secure password handling

## **API Routes**

### **Authentication**
- `POST /api/auth/register/` - Register new user
- `POST /api/token/` - Get JWT access token

### **Notes Management**
- `GET    /api/notes/` - List user's notes (paginated)
- `POST   /api/notes/` - Create new note
- `GET    /api/notes/<id>/` - Get note details
- `PATCH  /api/notes/<id>/` - Update note
- `PUT    /api/notes/<id>/` - Update note (full)
- `DELETE /api/notes/<id>/` - Delete note

## **Quick Setup**


# 1. Create and activate virtual environment

python -m venv venv
venv\Scripts\activate

# 2. Install dependencies

pip install django djangorestframework djangorestframework-simplejwt

# 3. Run migrations

python manage.py makemigrations
python manage.py migrate

# 4. Start server

python manage.py runserver
