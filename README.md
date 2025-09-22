# Stocks Watchlist API

A simple **FastAPI** backend serving stock data from Yahoo Finance, paired with a static **HTML UI** to display your watchlist.  

---

## Features

- Fetch stock details (price, change, change %) from Yahoo Finance using `yahooquery`.  
- Maintain a local `watchlist.json` of stock symbols.  
- Serve a clean HTML frontend showing your watchlist.  
- FastAPI backend with CORS enabled for easy frontend integration.  

---

## Project Structure

```
stocks-api/
│
├─ backend/
│   └─ main.py           # FastAPI app
├─ frontend/
│   └─ index.html        # UI
├─ watchlist.json        # List of stock symbols
└─ README.md
```

---

## Prerequisites

- Python 3.10+ installed on your system  
- Git (for version control)

---

## Installation & Setup

1. **Clone the repository**

```bash
git clone https://github.com/yourusername/stocks-api.git
cd stocks-api/backend
```

2. **Create a virtual environment** (recommended)

```bash
python -m venv .venv
```

3. **Activate the virtual environment**

- **Linux/macOS**

```bash
source .venv/bin/activate
```

- **Windows (CMD)**

```bash
.venv\Scripts\activate
```

- **Windows (PowerShell)**

```powershell
.venv\Scripts\Activate.ps1
```

4. **Install dependencies**

```bash
pip install fastapi uvicorn yahooquery
```

5. **Create `watchlist.json`** if it doesn’t exist:

```json
["AAPL", "TSLA", "MSFT"]
```

---

## Running the App

From the `backend` folder:

```bash
uvicorn main:app --reload
```

- `main` → your Python file name (`main.py`)  
- `app` → your FastAPI instance  
- `--reload` → automatically reloads the server when you make code changes  

### Access the API

- **Stocks API endpoint:** [http://127.0.0.1:8000/stocks](http://127.0.0.1:8000/stocks)  
- **Frontend UI:** [http://127.0.0.1:8000/static/index.html](http://127.0.0.1:8000/static/index.html)  

### Optional: Serve frontend at `/`

Add this to `main.py` to access the UI at the root:

```python
from fastapi.responses import FileResponse

@app.get("/")
def serve_frontend():
    return FileResponse(frontend_path / "index.html")
```

---

## Usage

1. Open the frontend in your browser.  
2. The table will display your watchlist stocks.  
3. Data refreshes automatically every 30 seconds.  

---

## GitHub Setup & `.gitignore`

1. **Create a new repository** on GitHub.  
2. **Add a `.gitignore`** file in your project root to ignore virtual environments and Python cache:

```
# Python
__pycache__/
*.py[cod]
*.env
*.venv

# Virtual environment
.venv/

# OS files
.DS_Store
Thumbs.db
```

3. **Push your code**:

```bash
git init
git add .
git commit -m "Initial commit"
git branch -M main
git remote add origin https://github.com/yourusername/stocks-api.git
git push -u origin main
```

---

## Dependencies

- [FastAPI](https://fastapi.tiangolo.com/)  
- [Uvicorn](https://www.uvicorn.org/)  
- [YahooQuery](https://pypi.org/project/yahooquery/)  

---

## License

MIT License – free to use and modify.

