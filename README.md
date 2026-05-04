# 🏢 Business Listings Dashboard

A full-stack web application that collects, stores, and visualizes business listings data. Built as part of the Honeybee Digital Python Development Internship Assignment.

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| Frontend | React.js + Vite |
| Backend API | FastAPI (Python) |
| Database | MySQL 8.0 |
| Charts | Recharts |
| HTTP Client | Fetch API |

---

## 📁 Project Structure

```
BUSINESS_DASHBOARD/
├── Backend/
│   ├── main.py          # FastAPI app with all API endpoints
│   ├── .env             # Environment variables (not pushed to GitHub)
│   └── .env.example     # Template for environment variables
├── Database/
│   └── database.sql     # MySQL schema + sample data dump
├── Frontend/
│   └── src/
│       ├── Dashboard.jsx    # Main dashboard component
│       ├── Dashboard.css    # Dashboard styles
│       ├── main.jsx         # React entry point
│       └── index.css        # Global styles
├── Scraper/
│   └── scraper.py       # Data collection module
├── .gitignore
├── .env.example
└── README.md
```

---

## ⚙️ Setup Instructions

### Prerequisites
- Python 3.10+
- Node.js 18+
- MySQL 8.0

---

### 1. Clone the Repository
```bash
git clone https://github.com/yourusername/business-dashboard.git
cd business-dashboard
```

---

### 2. Database Setup
Open MySQL and run:
```bash
mysql -u root -p < Database/database.sql
```
Or open `Database/database.sql` in MySQL Workbench and execute it.

---

### 3. Backend Setup
```bash
cd Backend
pip install fastapi uvicorn mysql-connector-python python-dotenv
```

Create your `.env` file (copy from `.env.example`):
```bash
cp .env.example .env
```

Edit `.env` with your MySQL credentials:
```
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=your_mysql_password
DB_NAME=business_dashboard
```

Start the FastAPI server:
```bash
uvicorn main:app --reload
```

API will be running at: `http://localhost:8000`
Interactive docs at: `http://localhost:8000/docs`

---

### 4. Insert Data
Once the backend is running, go to `http://localhost:8000/docs`:
- Open **POST** `/listings/bulk-insert`
- Click **Try it out** → **Execute**
- This will insert 551 business listings into MySQL

---

### 5. Frontend Setup
```bash
cd Frontend
npm install
npm run dev
```

Dashboard will be running at: `http://localhost:5173`

---

## 🔌 API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| POST | `/listings/bulk-insert` | Insert all scraped listings into MySQL |
| GET | `/dashboard/city-count` | City-wise business count |
| GET | `/dashboard/category-count` | Category-wise business count |
| GET | `/dashboard/source-count` | Source-wise business count |

---

## 📊 Dashboard Features

- **Stat Cards** — Total listings, cities covered, categories, top source
- **City-wise Bar Chart** — Listings per city
- **Source-wise Bar Chart** — Listings per data source
- **Category Pie Chart** — Business type distribution
- **Category Table** — Ranked breakdown with percentage share

---

## Scraping Approach

Real-time scraping from **Justdial** and **Sulekha** was attempted but avoided for the following reasons:

- Both platforms explicitly prohibit automated scraping in their Terms of Service
- Both sites use JavaScript rendering and anti-bot protection, making reliable scraping unfeasible

As permitted by the assignment guidelines:
> *"You may use mock/sample data if scraping is restricted (clearly explain your approach)"*

**Mock data** of **551 realistic Indian business listings** was generated programmatically covering:
- 10 major Indian cities (Mumbai, Delhi, Bangalore, Hyderabad, Chennai, Pune, Kolkata, Ahmedabad, Jaipur, Lucknow)
- 10 business categories (Restaurant, Healthcare, Education, Retail, Finance, Real Estate, Automotive, Salon & Spa, Electronics, Gym & Fitness)
- 4 sources (Justdial, Sulekha, IndiaMart, Google Maps)

---

## ⚠️ Challenges Faced

- **JustDial/Sulekha blocking** — Both sites use JavaScript rendering and aggressive anti-bot measures, making `requests` + `BeautifulSoup` scraping return empty results. Switched to mock data as per assignment guidelines.
- **MySQL PATH issue on Windows** — MySQL was installed but not added to system PATH. Resolved by manually adding `C:\Program Files\MySQL\MySQL Server 8.0\bin` to environment variables.
- **CORS configuration** — React (port 5173) and FastAPI (port 8000) run on different ports. Resolved using `fastapi.middleware.cors`.

---
