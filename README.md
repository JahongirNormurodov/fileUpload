# Django File Upload with Swagger API Documentation

This Django project includes file upload functionality with complete Swagger/OpenAPI documentation.

## Setup

1. **Create and activate virtual environment:**
   ```bash
   uv venv
   source .venv/bin/activate
   ```

2. **Install dependencies:**
   ```bash
   uv pip install -e .
   ```

3. **Run migrations:**
   ```bash
   python manage.py migrate
   ```

4. **Start the development server:**
   ```bash
   python manage.py runserver
   ```

## API Endpoints

### Swagger Documentation
- **Swagger UI**: http://127.0.0.1:8000/api/docs/
- **ReDoc**: http://127.0.0.1:8000/api/redoc/
- **OpenAPI Schema**: http://127.0.0.1:8000/api/schema/

### File Upload API
- **POST** `/api/files/` - Upload a new file
- **GET** `/api/files/` - List all uploaded files
- **GET** `/api/files/{id}/` - Get specific file details
- **PUT** `/api/files/{id}/` - Update file
- **DELETE** `/api/files/{id}/` - Delete file

### Traditional Web Interface
- **GET/POST** `/` - HTML form for file upload

## Using the Swagger UI

1. Open http://127.0.0.1:8000/api/docs/ in your browser
2. Click on the **POST /api/files/** endpoint
3. Click "Try it out"
4. Fill in:
   - **title**: Enter a title for your file
   - **file**: Click "Choose File" and select a file to upload
5. Click "Execute"
6. View the response with the uploaded file details

## Testing File Upload with curl

```bash
curl -X POST http://127.0.0.1:8000/api/files/ \
  -H "Content-Type: multipart/form-data" \
  -F "title=My Document" \
  -F "file=@/path/to/your/file.pdf"
```

## Features

- ✅ Complete REST API for file uploads
- ✅ Swagger UI with interactive file upload testing
- ✅ ReDoc alternative documentation
- ✅ Support for any file type
- ✅ File metadata (title, upload date)
- ✅ CRUD operations (Create, Read, Update, Delete)
- ✅ Traditional HTML form interface
- ✅ Media files served in development mode

## Project Structure

```
fileUpload-main/
├── djangoproject1/          # Project settings
│   ├── settings.py          # Django settings with DRF & Swagger config
│   └── urls.py              # Main URL configuration
├── main/                    # Main app
│   ├── models.py            # UploadedFile model
│   ├── serializers.py       # DRF serializers
│   ├── views.py             # API viewsets and form views
│   ├── urls.py              # App URL routing
│   └── Templates/           # HTML templates
├── media/uploads/           # Uploaded files storage
└── pyproject.toml           # Project dependencies
```

## Dependencies

- Django 6.0.5+
- Django REST Framework 3.15.2+
- drf-spectacular 0.28.0+ (Swagger/OpenAPI)
