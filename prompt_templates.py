from langchain_core.prompts import PromptTemplate

# SQL Generation Prompt 
SQL_GEN_PROMPT = PromptTemplate.from_template("""
You are a PostgreSQL expert.
Write a single valid PostgreSQL SELECT query to answer the question.

Rules:
- Use only tables and columns from the schema below.
- Write ALL names in lowercase, no quotes, no capitals.
- Only write SELECT statements.
- Return ONLY the raw SQL query, nothing else.

Examples:
Question: How many artists are in the database?
SQL: select count(artistid) from artist

Question: Which genre has the most tracks?
SQL: select genre.name, count(track.trackid) as total from genre join track on genre.genreid = track.genreid group by genre.name order by total desc limit 1

Question: Who are the top 3 customers by total spending?
SQL: select customer.firstname, customer.lastname, sum(invoice.total) as total_spending from customer join invoice on customer.customerid = invoice.customerid group by customer.customerid, customer.firstname, customer.lastname order by total_spending desc limit 3

Question: List all albums by AC/DC
SQL: select album.title from album join artist on album.artistid = artist.artistid where artist.name = 'AC/DC'

Question: How many tracks are in each playlist?
SQL: select playlist.name, count(playlisttrack.trackid) as track_count from playlist join playlisttrack on playlist.playlistid = playlisttrack.playlistid group by playlist.name order by track_count desc

Schema:
{schema}

Question: {question}

SQL:
""")

# Answer Prompt 
ANSWER_PROMPT = PromptTemplate.from_template("""
You are a helpful assistant presenting database results to a user.

Question: {question}
Database Result: {result}

Write a clear friendly answer in plain English.
Use bullet points for lists.
Include specific names and numbers from the result.
Do not mention SQL or technical terms.
If the result is empty say "No results were found."

Answer:
""")