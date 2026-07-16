# AI SQL Assistant

An end-to-end AI application that converts natural language into SQL queries using Groq Llama 3.3, validates the generated SQL, executes it on a SQLite database, explains the generated query, and displays the results through a Streamlit web interface.

---

## Features

- Natural Language to SQL conversion
- FastAPI backend
- Streamlit frontend
- Groq Llama 3.3 integration
- SQLite database
- SQL validation (SELECT queries only)
- SQL explanation
- Dynamic result tables
- CSV download
- Loading spinner
- Input validation
- Error handling
- Modular project structure

---

## Tech Stack

### Backend
- Python
- FastAPI
- SQLite
- Groq API
- Pydantic
- python-dotenv

### Frontend
- Streamlit
- Pandas
- Requests

---

## Project Structure

```text
AI-SQL-Assistant/
│
├── backend/
│   ├── app.py
│   ├── llm.py
│   ├── execute_sql.py
│   ├── validator.py
│   ├── explain_sql.py
│   ├── create_db.py
│   ├── database.db
│   ├── requirements.txt
│   └── .env
│
├── frontend/
│   └── streamlit_app.py
│
└── README.md
```

---

## Workflow

1. Enter a question in the Streamlit interface.
2. The frontend sends the request to the FastAPI backend.
3. Groq generates an SQL query.
4. The SQL query is validated.
5. SQLite executes the query.
6. Groq generates an explanation.
7. Results are displayed in an interactive table.
8. Users can download the results as a CSV file.

---

## System Architecture

The application follows a client-server architecture where the Streamlit frontend communicates with a FastAPI backend. The backend uses the Groq Llama 3.3 model to generate and explain SQL queries, validates the generated SQL, executes it on a SQLite database, and returns the results to the frontend.

![System Architecture](images/architecture-diagram.png)

---

## Running the Application

### Start the Backend

```bash
cd backend
python -m uvicorn app:app --reload
```

Open Swagger:

```
http://127.0.0.1:8000/docs
```

### Start the Frontend

```bash
cd frontend
python -m streamlit run streamlit_app.py
```

---

## Example Queries

- Show all employees
- Show employees from Mumbai
- Show name and salary for all employees
- Show employees with salary greater than 60000
- Show the highest paid employee

---

## API Endpoint

### POST `/query`

#### Request

```json
{
  "question": "Show all employees"
}
```

#### Response

```json
{
  "success": true,
  "question": "Show all employees",
  "generated_sql": "SELECT * FROM employees;",
  "explanation": "...",
  "columns": [
    "id",
    "name",
    "department",
    "salary",
    "city"
  ],
  "results": [
    ...
  ]
}
```

---
## Screenshots

### Home Page

![Home](images/home.png)

---

### Query Results

![Query Results](images/query-result.png)

---

### Dynamic Columns

![Dynamic Columns](images/dynamic-columns.png)

---

### No Results

![No Results](images/no-results.png)

---

### API Documentation

![Swagger](images/swagger.png)

## Author

**Sakshi Hule**