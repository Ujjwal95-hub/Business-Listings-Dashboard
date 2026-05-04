import sys
sys.path.append("D:/VS Code/business_dashboard/Scraper")

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from scraper import scrape
import mysql.connector
from dotenv import load_dotenv
import os


load_dotenv()

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173",
                   "http://127.0.0.1:5173"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

def get_db():
    return mysql.connector.connect(
        host=os.getenv("DB_HOST"),
        user=os.getenv("DB_USER"),
        password=os.getenv("DB_PASSWORD"),
        database=os.getenv("DB_NAME")
    )

@app.post("/listings/bulk-insert")
def bulk_insert_listings():
    data = scrape()
    db = get_db()
    cursor = db.cursor()
    for item in data:
        cursor.execute("""
            INSERT INTO listing_master
            (business_name, category, city, address, phone_number, source)
            VALUES (%s, %s, %s, %s, %s, %s)
        """, (item["business_name"], item["category"], item["city"], 
              item["address"], item["phone_number"], item["source"]))
        
    db.commit()
    return {"inserted": len(data)}

@app.get("/dashboard/city-count")
def city_count():
    db = get_db()
    cursor = db.cursor(dictionary=True)
    cursor.execute("SELECT city, COUNT(*) as count FROM listing_master GROUP BY city ORDER BY count DESC")
    result = cursor.fetchall()
    cursor.close()
    db.close()
    return result
    
@app.get("/dashboard/category-count")
def category_count():
    db = get_db()
    cursor = db.cursor(dictionary=True)
    cursor.execute("SELECT category, COUNT(*) as count FROM listing_master GROUP BY category ORDER BY count DESC")
    result = cursor.fetchall()
    cursor.close()
    db.close()
    return result

@app.get("/dashboard/source-count")
def source_count():
    db = get_db()
    cursor = db.cursor(dictionary=True)
    cursor.execute("SELECT source, COUNT(*) as count FROM listing_master GROUP BY source ORDER BY count DESC")
    result = cursor.fetchall()
    cursor.close()
    db.close()
    return result