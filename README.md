# CeleryFastAPI PDF Conversion 
This project is a **FastAPI application** that converts documents (e.g., DOCX) to PDF using **LibreOffice** and **Celery workers** with Redis as the message broker.

---

## 1. Project Overview

- FastAPI backend to handle document conversion requests.
- Celery workers convert DOCX → PDF using LibreOffice.
- Redis as broker & result backend.
- Converted files stored in `./converted_files`.

---

## 2. Start Development Stack
* Start in foreground (logs attached)
```
docker compose up --build
```
* OR start in background (detached)
````
docker compose up -d --build
````

* Check logs:
````
docker compose logs -f fastapi_app
docker compose logs -f celery_worker1
````
* Stop:
````
docker compose down
````

### 3. Start Production Stack
````
docker compose -f docker-compose.prod.yml up -d --build
````

* Check status:
````
docker compose -f docker-compose.prod.yml ps
````
* View logs:
````
docker compose -f docker-compose.prod.yml logs -f fastapi_app
docker compose -f docker-compose.prod.yml logs -f celery_worker1
````
* Stop production stack:
````
docker compose -f docker-compose.prod.yml down
````

### 4. API Endpoints
* Convert file: POST /convert/

* Upload DOCX file → enqueues conversion task.

* Check result: GET /result/{task_id}

* Returns converted PDF path.

* Docs available at http://localhost:8000/docs

### 5. Notes
* Converted files are saved in ./converted_files.

* Celery workers run with concurrency 2 by default.

* Redis and workers must run before FastAPI handles requests.

* Production: Always use detached mode (-d) to keep services running.

* For security, consider running Celery workers as a non-root user.