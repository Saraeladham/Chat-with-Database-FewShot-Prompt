# 🎵 Chinook Chat — Few-Shot Prompting Version

A conversational database query system that lets anyone ask questions
about a music database in plain English — no SQL knowledge required.

This is **Version 2** which uses **Few-Shot Prompting** to guide the LLM
with concrete examples before generating SQL queries.

> Version 1 (Basic/Zero-Shot) → [Chat-with-Database-Basic-Prompt](https://github.com/Saraeladham/Chat-with-Database---Basic-Prompt)

---

## 💡 What Is Few-Shot Prompting?

Few-shot prompting means giving the LLM example question-SQL pairs
before asking it to generate a new query. This helps the model
understand the expected output format and style.

```
# Zero-Shot (Version 1) — no examples, just rules
"Write a SQL query to answer the question..."

# Few-Shot (Version 2) — examples provided before the question
Question: How many artists are in the database?
SQL: select count(artistid) from artist

Question: Which genre has the most tracks?
SQL: select genre.name, count(track.trackid) from genre ...

Question: {new question}     ← LLM learns from examples above
SQL:
```

---

## 🗂️ Project Structure

```
Chinhook2/
├── app.py                 ← Streamlit chat interface
├── db_connection.py       ← Railway PostgreSQL connection
├── schema_loader.py       ← Live schema inspector
├── query_chain.py         ← Full pipeline + safety validation
├── prompt_templates.py    ← Few-shot SQL prompt (main difference from v1)
├── deploy.py              ← CSV → PostgreSQL uploader
├── test.py                ← Verification + test suite
├── __init__.py            ← Package exports
├── requirements.txt       ← Dependencies
└── .env.example           ← Environment variable template
```

---

## ⚙️ Setup & Installation

### 1. Clone the repository
```bash
git clone https://github.com/Saraeladham/Chat-with-Database-FewShot-Prompt.git
cd Chat-with-Database-FewShot-Prompt
```

### 2. Create virtual environment
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Mac/Linux
python -m venv venv
source venv/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure environment variables
```bash
# copy the template
copy .env.example .env
```

Open `.env` and fill in your values:
```env
DATABASE_URL=postgresql://user:password@host:port/dbname
GROQ_API_KEY=your-groq-api-key-here
```

### 5. Get your API keys

**Groq API Key (free):**
1. Go to → https://console.groq.com
2. Sign up → API Keys → Create API Key
3. Copy and paste into `.env`

**Railway PostgreSQL:**
1. Go to → https://railway.app
2. New Project → Deploy PostgreSQL
3. Connect tab → copy the DATABASE_URL
4. Paste into `.env`

### 6. Upload data to Railway
```bash
python deploy.py
```

### 7. Verify everything works
```bash
python test.py
```

### 8. Launch the app
```bash
streamlit run app.py
```

---

## 💬 Example Questions

```
Who are the top 5 customers by total spending?
Which genre has the most tracks?
List all albums by AC/DC
What is the average invoice total by country?
How many tracks are in each playlist?
Which employee manages the most customers?
Find all customers from Canada
What are the top 10 best-selling tracks?
```

---

## 🔄 Pipeline Flow

```
User Question
     ↓
Schema Loader — reads live table/column names from PostgreSQL
     ↓
Few-Shot Prompt — examples + schema + question sent to LLM
     ↓
Groq LLaMA 3.3 70B — generates SQL query
     ↓
Safety Validation — regex blocks DROP/DELETE/UPDATE
     ↓
PostgreSQL on Railway — executes the SQL
     ↓
Groq LLaMA 3.3 70B — converts result to natural language
     ↓
Streamlit UI — displays answer + SQL viewer
```

---

## 🧠 Prompt Engineering

This version uses **Few-Shot Prompting** — the key technique that
differentiates it from Version 1.

| Technique | Version 1 | Version 2 |
|---|---|---|
| Zero-Shot | ✅ | ❌ |
| Few-Shot | ❌ | ✅ |
| Role Prompting | ✅ | ✅ |
| Instruction-Based | ✅ | ✅ |

**Why Few-Shot works better:**
- LLM learns the expected SQL style from examples
- Reduces capitalization and quoting errors
- More consistent output format
- Better handling of multi-table JOIN queries

---

## 🛡️ Safety Features

- Regex hard-block on destructive SQL keywords (`DROP`, `DELETE`, `UPDATE`, `INSERT`, `ALTER`)
- Multiple statement detection (blocks SQL injection via semicolons)
- Scoped DB access — LangChain only sees the 11 allowed tables

---

## 🗄️ Database Tables

| Table | Description |
|---|---|
| artist | Music artists |
| album | Albums linked to artists |
| track | Individual tracks |
| genre | Music genres |
| mediatype | Media formats |
| playlist | Playlists |
| playlisttrack | Playlist-track relationships |
| customer | Customer information |
| invoice | Purchase invoices |
| invoiceline | Individual invoice line items |
| employee | Store employees |

---

## 🚀 Tech Stack

| Component | Technology |
|---|---|
| LLM | Groq API — LLaMA 3.3 70B |
| Framework | LangChain |
| Database | PostgreSQL on Railway |
| ORM | SQLAlchemy |
| Interface | Streamlit |
| Language | Python 3.11 |
| Secrets | python-dotenv |

---

## 📦 Requirements

```
langchain
langchain-community
langchain-groq
sqlalchemy
psycopg2-binary
streamlit
python-dotenv
pandas
```

---

## 🔗 Related

- Version 1 (Basic Prompt) → https://github.com/Saraeladham/Chat-with-Database---Basic-Prompt