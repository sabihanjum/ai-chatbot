# Bonus: External Data Integration Ideas

This document provides implementation ideas for the optional bonus requirement.

---

## 🌟 Bonus Enhancement Options

### Option 1: Google Sheets Integration (Easiest) ⭐

**Use Case:** Dynamic FAQ management

**Implementation:**
1. Create Google Sheets with FAQ data
2. Use `gspread` library
3. Periodically sync to knowledge base
4. Auto-reindex when updated

**Code snippet:**
```python
import gspread
from oauth2client.service_account import ServiceAccountCredentials

def sync_google_sheets():
    scope = ['https://spreadsheets.google.com/feeds']
    creds = ServiceAccountCredentials.from_json_keyfile_name('credentials.json', scope)
    client = gspread.authorize(creds)
    
    sheet = client.open("FAQ Database").sheet1
    faqs = sheet.get_all_records()
    
    # Convert to text and reindex
    for faq in faqs:
        text = f"Q: {faq['Question']}\nA: {faq['Answer']}"
        # Add to knowledge base
```

**Benefits:**
- Non-technical users can update
- Real-time content management
- Easy collaboration

---

### Option 2: REST API Integration (Moderate) ⭐⭐

**Use Case:** Live product data, pricing, inventory

**Example APIs:**
- Public APIs: OpenWeatherMap, NewsAPI
- Mock APIs: JSONPlaceholder, ReqRes
- Your own API: Product catalog

**Implementation:**
```python
import requests

def fetch_external_data(query):
    # Example: Fetch product info
    response = requests.get(f"https://api.example.com/products?q={query}")
    products = response.json()
    
    # Format for RAG context
    context = "\n".join([
        f"Product: {p['name']}, Price: ${p['price']}"
        for p in products
    ])
    return context

# In rag_engine.py:
def query_with_api(self, user_query):
    # Get vector search results
    doc_context = self.vector_store.search(...)
    
    # Add API data
    api_context = fetch_external_data(user_query)
    
    # Combine contexts
    full_context = f"{doc_context}\n\nLive Data:\n{api_context}"
    # Send to LLM
```

**Benefits:**
- Real-time information
- Extends chatbot knowledge
- Shows API integration skills

---

### Option 3: MindsDB Integration (Advanced) ⭐⭐⭐

**Use Case:** Query databases with natural language

**Setup:**
1. Install MindsDB
2. Connect to your database
3. Use MindsDB as AI layer

**Implementation:**
```python
from mindsdb_sdk import connect

# Connect to MindsDB
server = connect('http://localhost:47334')

# Query with natural language
query = "SELECT * FROM products WHERE category = 'electronics' LIMIT 5"
result = server.query(query)

# Use in RAG context
for row in result:
    context += f"Product: {row['name']}, Stock: {row['stock']}\n"
```

**Benefits:**
- Direct database queries
- No SQL knowledge needed by users
- Powerful for data-driven apps

---

### Option 4: SQLite Database (Simple) ⭐

**Use Case:** Structured data storage (users, transactions, logs)

**Implementation:**
```python
import sqlite3

# Create database
conn = sqlite3.connect('data.db')
cursor = conn.cursor()

cursor.execute('''
    CREATE TABLE IF NOT EXISTS products (
        id INTEGER PRIMARY KEY,
        name TEXT,
        description TEXT,
        price REAL
    )
''')

# Query in chatbot
def get_product_info(product_name):
    cursor.execute(
        "SELECT * FROM products WHERE name LIKE ?", 
        (f"%{product_name}%",)
    )
    return cursor.fetchall()

# Add to RAG context
```

**Benefits:**
- No external dependencies
- Fast queries
- Easy to set up

---

### Option 5: CSV/JSON Files (Simplest) ⭐

**Use Case:** Static datasets

**Implementation:**
```python
import pandas as pd

# Load data
df = pd.read_csv('products.csv')

# Search
def search_data(query):
    results = df[df['name'].str.contains(query, case=False)]
    return results.to_dict('records')

# Add to context
def enrich_context(query, vector_context):
    data_results = search_data(query)
    data_context = "\n".join([
        f"{r['name']}: {r['description']}" 
        for r in data_results
    ])
    return f"{vector_context}\n\nRelated Products:\n{data_context}"
```

**Benefits:**
- No setup required
- Works offline
- Easy to update

---

## 🚀 Implementation Example (Google Sheets)

### Step 1: Set Up Google Sheets API

1. Go to [Google Cloud Console](https://console.cloud.google.com)
2. Create new project
3. Enable Google Sheets API
4. Create service account
5. Download credentials.json

### Step 2: Install Dependencies

```bash
pip install gspread oauth2client
```

### Step 3: Create Integration

```python
# src/google_sheets_sync.py
import gspread
from oauth2client.service_account import ServiceAccountCredentials
import os

class GoogleSheetsSync:
    def __init__(self, sheet_name):
        scope = [
            'https://spreadsheets.google.com/feeds',
            'https://www.googleapis.com/auth/drive'
        ]
        
        creds = ServiceAccountCredentials.from_json_keyfile_name(
            'credentials.json', scope
        )
        self.client = gspread.authorize(creds)
        self.sheet = self.client.open(sheet_name).sheet1
    
    def fetch_faqs(self):
        """Fetch all FAQs from sheet"""
        records = self.sheet.get_all_records()
        return records
    
    def format_for_indexing(self, records):
        """Convert to text format for indexing"""
        texts = []
        for record in records:
            text = f"""
Question: {record['Question']}
Category: {record['Category']}
Answer: {record['Answer']}
Keywords: {record['Keywords']}
            """.strip()
            texts.append(text)
        return texts

# Usage in index_documents.py:
from src.google_sheets_sync import GoogleSheetsSync

sheets_sync = GoogleSheetsSync("FAQ Database")
faqs = sheets_sync.fetch_faqs()
faq_texts = sheets_sync.format_for_indexing(faqs)

# Add to knowledge base
for text in faq_texts:
    all_chunks.append(text)
```

### Step 4: Document in README

Add to README:
```markdown
## 🌟 Bonus: External Data Integration

This chatbot integrates with **Google Sheets** for dynamic FAQ management.

### Setup:
1. Create Google Sheets with columns: Question, Category, Answer, Keywords
2. Share with service account email
3. Place `credentials.json` in project root
4. Run indexing with: `python scripts/index_documents.py --include-sheets`

### Benefits:
- ✅ Non-technical users can update FAQs
- ✅ Real-time content management
- ✅ Team collaboration
```

---

## 📊 What Evaluators Look For

1. **Clean Integration**
   - Well-structured code
   - Error handling
   - Configuration management

2. **Meaningful Use**
   - Actually enhances chatbot responses
   - Not just for show
   - Clear use case

3. **Clear Documentation**
   - How data flows
   - Setup instructions
   - Example queries

4. **Working Demo**
   - Show it in video
   - Demonstrate value
   - Explain choices

---

## 💡 Recommendation

**For this assessment, I recommend:**

**Option 1: CSV/JSON (if short on time)**
- Takes 30 minutes to implement
- Shows understanding
- No external dependencies

**Option 2: Google Sheets (if want to impress)**
- Takes 1-2 hours
- Shows real-world application
- Impressive but simple

**Skip if:**
- Time is tight
- Focus on core RAG quality
- Better to perfect main features

**Remember:** Bonus is optional! A solid core implementation matters more than a rushed bonus feature.

---

## 📝 Bonus Section in Video

If you implement bonus:

**Show in video (1 min):**
1. "I also added external data integration"
2. Show the data source (Sheet/CSV/API)
3. Demo query that uses it
4. Explain how it enriches responses
5. "This shows how the chatbot can connect to real-time data"

**Keep it brief** - don't let it overshadow core RAG implementation!

---

Good luck! 🚀
