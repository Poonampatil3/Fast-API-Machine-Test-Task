# FastAPI Machine Test

This project is a FastAPI CRUD API with MySQL and SQLAlchemy.

It provides:
- Category CRUD APIs
- Product CRUD APIs
- One-to-many relationship: one category has many products
- Server-side pagination for list APIs

## 1. Tech Stack
- Python 3.10+
- FastAPI
- Uvicorn
- SQLAlchemy
- MySQL (via PyMySQL)
- Pydantic v2

## 2. Project Structure
- app/main.py: FastAPI app and router registration
- app/database.py: DB URL loading, SQLAlchemy engine, session
- app/models.py: Category and Product ORM models
- app/schemas.py: Request/response models
- app/crud.py: DB operations
- app/routers/category.py: Category endpoints
- app/routers/product.py: Product endpoints
- app/dependencies.py: DB dependency and health check

## 3. Installation Steps
Run these commands from the project root.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

If PowerShell blocks activation, run this once in PowerShell as Administrator:

```powershell
Set-ExecutionPolicy RemoteSigned
```

## 4. MySQL Setup (Important)
Use MySQL root/admin account and run:

```sql
CREATE DATABASE IF NOT EXISTS fastapi_db;

CREATE USER IF NOT EXISTS 'fastapi_user'@'localhost' IDENTIFIED BY 'Poonam@123';
ALTER USER 'fastapi_user'@'localhost' IDENTIFIED BY 'Poonam@123';

GRANT ALL PRIVILEGES ON fastapi_db.* TO 'fastapi_user'@'localhost';
FLUSH PRIVILEGES;
```

## 5. Environment Configuration
You can run with default values already coded in app/database.py, or set DATABASE_URL explicitly.

Recommended command before starting server:

```powershell
$env:DATABASE_URL='mysql+pymysql://fastapi_user:Poonam%40123@localhost:3306/fastapi_db'
```

Note: `@` in password must be URL-encoded as `%40` in DATABASE_URL.

## 6. Create Tables
Run this once after DB is ready:

```powershell
.\.venv\Scripts\python.exe -c "from app.database import engine; from app.models import Base; Base.metadata.create_all(bind=engine); print('Tables created successfully')"
```

## 7. Server Startup Command
Use this startup command:

```powershell
.\.venv\Scripts\python.exe -m uvicorn app.main:app --host 127.0.0.1 --port 8000 --workers 1
```

Open API docs in browser:
- http://127.0.0.1:8000/docs
- http://127.0.0.1:8000/redoc

## 8. API Endpoints
Category APIs:
- GET /api/categories?page=1
- POST /api/categories
- GET /api/categories/{id}
- PUT /api/categories/{id}
- DELETE /api/categories/{id}

Product APIs:
- GET /api/products?page=1
- POST /api/products
- GET /api/products/{id}
- PUT /api/products/{id}
- DELETE /api/products/{id}

## 9. Example Testing Flow (Swagger)
1. POST /api/categories
```json
{ "name": "Electronics" }
```

2. POST /api/categories
```json
{ "name": "Clothing" }
```

3. GET /api/categories
Expected example:
```json
[
  { "id": 1, "name": "Electronics" },
  { "id": 2, "name": "Clothing" }
]
```

4. POST /api/products
```json
{ "name": "Laptop", "price": 999, "category_id": 1 }
```

5. GET /api/products
Expected example:
```json
[
  {
    "id": 1,
    "name": "Laptop",
    "price": 999,
    "category": {
      "id": 1,
      "name": "Electronics"
    }
  }
]
```

## 10. Database Design Details
Actual ORM schema used by this codebase:

categories table:
- id: Integer, primary key, indexed
- name: String(255), not null

products table:
- id: Integer, primary key, indexed
- name: String(255), not null
- price: Integer, not null
- category_id: Integer, foreign key -> categories.id

Relationship:
- Category.products: one-to-many
- Product.category: many-to-one
- Cascade delete enabled from category to products at ORM level

## 11. Verify Data in MySQL
Login:

```powershell
mysql -u fastapi_user -p
```

Then run:

```sql
USE fastapi_db;
SHOW TABLES;
SELECT * FROM categories;
SELECT * FROM products;

SELECT p.id, p.name, p.price, c.name AS category_name
FROM products p
JOIN categories c ON p.category_id = c.id;
```

## 12. Push Code to GitHub
From project root:

```powershell
git init
git add .
git commit -m "Initial FastAPI machine test"
git branch -M main
git remote add origin <YOUR_GITHUB_REPO_URL>
git push -u origin main
```

If repo is already initialized, only run:

```powershell
git add .
git commit -m "Update README with setup and database details"
git push
```

## 13. Common Errors and Fix
1. Access denied for MySQL user
- Re-run MySQL user creation and GRANT commands in section 4.
- Confirm password is exactly `Poonam@123`.

2. 503 Database is unavailable
- Check DATABASE_URL value.
- Check MySQL service is running.

3. Category or Product not found (404)
- This is expected if requested id does not exist.
- Create data first using POST endpoints.

4. No module named app
- Run commands from project root directory only.
