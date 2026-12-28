# URL Shortener

A backend URL Shortener application built using **Python, FastAPI, and PostgreSQL**. It converts long URLs into short, shareable links and redirects users to their original destinations.

## Features

- **URL Shortening:** Converts long URLs into short URLs.
- **Unique Short Codes:** Generates 8-character short codes using lowercase letters and digits.
- **URL Redirection:** Redirects users to the original URL using the generated short code.
- **Retrieve Original URL:** Fetches the original URL using its short code.
- **PostgreSQL Integration:** Stores and retrieves URL records from a PostgreSQL database.
- **Database Management:** Uses Psycopg for database connectivity and SQL queries.

## Tech Stack

- **Language:** Python
- **Framework:** FastAPI
- **Database:** PostgreSQL
- **Database Driver:** Psycopg
- **Server:** Uvicorn
- **Environment Management:** Python dotenv

## Project Structure

```text
url-shortener/
│
├── app/
│   ├── db/
│   │   ├── connection.py
│   │   ├── initialize.py
│   │   └── schema.py
│   │
│   ├── services/
│   │   ├── short_code.py
│   │   └── url_service.py
│   │
│   ├── url_router.py
│   ├── redirect_router.py
│   └── main.py
│
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Vivek-Singh-z7/url-shortener.git
```

### 2. Navigate to the Project Directory

```bash
cd url-shortener
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

Activate the environment:

**Windows:**
```bash
venv\Scripts\activate
```

**Linux / macOS:**
```bash
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Configure Environment Variables

Create a `.env` file in the project root and configure your PostgreSQL database credentials.

```env
DB_NAME=your_database_name
DB_USER=your_username
DB_PASSWORD=your_password
DB_HOST=localhost
DB_PORT=5432
```

### 6. Run the Application

```bash
uvicorn app.main:app --reload
```

The application will be available at:

```text
http://127.0.0.1:8000
```

## API Documentation

FastAPI provides interactive API documentation.

Once the application is running, visit:

- **Swagger UI:** http://127.0.0.1:8000/docs
- **ReDoc:** http://127.0.0.1:8000/redoc

Use these interfaces to explore and test the available endpoints.

## How It Works

1. The user submits a long URL.
2. The application generates a unique short code.
3. The original URL and short code are stored in PostgreSQL.
4. The user receives a short URL.
5. When someone accesses the short URL, the application retrieves the original URL using the short code and redirects the request.

## Future Improvements

- User authentication and authorization.
- User-specific URL management.
- URL deletion and updating.
- Click tracking and analytics.
- Custom short URLs.
- Expiration dates for shortened URLs.

## Author

**Vivek Singh**

- GitHub: [Vivek-Singh-z7](https://github.com/Vivek-Singh-z7)
- LinkedIn: [Vivek Singh](https://linkedin.com/in/vivek-singh-z7)
- LeetCode: [vivek_singh_z7](https://leetcode.com/u/vivek_singh_z7/)

---

*Built as a backend development project to practise Python, REST API development, database integration, and application architecture.*