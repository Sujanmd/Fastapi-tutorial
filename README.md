# FastAPI Tutorial - Product Inventory

A full-stack product inventory management system built with a **Python FastAPI** backend connected to a **PostgreSQL** database, and a dynamic **React** frontend.

---

## Features

- **Robust REST API**: Built with FastAPI, utilizing automatic Pydantic validation and interactive OpenAPI/Swagger docs.
- **Relational Storage**: Integrates with PostgreSQL using SQLAlchemy for full CRUD database persistence.
- **CORS Configured**: Pre-configured to support local development on common ports (`3000`, `5173`, `8000`).
- **Interactive UI**:
  - Add, edit, and delete products in real-time.
  - Quick-search filter by ID, name, or description.
  - Column sorting (ID, Name, Price, Quantity) with dynamic order indicators.
  - Beautiful visual feedback and modern responsive design.

---

## Project Structure

```
├── database.py             # Database creation and engine setup
├── database_models.py      # SQLAlchemy database models
├── main.py                 # FastAPI application, middleware, and routes
├── models.py               # Pydantic schemas/models
├── .gitignore              # Git ignored patterns
├── README.md               # Setup and project guides
└── frontend/               # React client application
    ├── public/             # Public web assets (index.html, etc.)
    ├── src/                # React source files (App.js, components, CSS)
    └── package.json        # Frontend scripts and dependencies
```

---

## Setup & Running

### 1. Backend Setup (FastAPI)

1. **Activate the Virtual Environment**:
   - On Windows:
     ```bash
     env\Scripts\activate
     ```
   - On macOS/Linux:
     ```bash
     source env/bin/activate
     ```

2. **Configure PostgreSQL Connection**:
   Update `db_url` in [database.py](file:///c:/Users/Sujan%20MD/Documents/_projects/sample/fastapi/database.py) with your database credentials:
   ```python
   db_url = "postgresql://<username>:<password>@localhost:5432/<database_name>"
   ```

3. **Start the API Server**:
   ```bash
   uvicorn main:app --reload
   ```
   The backend will be available at `http://localhost:8000`. You can access the interactive Swagger UI documentation at `http://localhost:8000/docs`.

---

### 2. Frontend Setup (React)

1. **Navigate to the frontend directory**:
   ```bash
   cd frontend
   ```

2. **Install node dependencies**:
   ```bash
   npm install
   ```

3. **Run the React Dev Server**:
   ```bash
   npm start
   ```
   The React client will launch at `http://localhost:3000`.

---

## API Endpoints Reference

| Method | Endpoint | Description |
| :--- | :--- | :--- |
| **GET** | `/products` | Fetch all products from the database |
| **GET** | `/products/{id}` | Fetch a specific product by its ID |
| **POST** | `/products` | Create a new product (validates ID uniqueness) |
| **PUT** | `/products/{id}` | Update product details |
| **DELETE**| `/products/{id}` | Delete a product |
