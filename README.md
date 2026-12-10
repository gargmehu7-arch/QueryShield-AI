🛡️ QueryShield AI

QueryShield AI is a secure Natural-Language-to-SQL analytics application built with Google Gemini and Streamlit. It translates plain English business questions into executable SQL queries while enforcing strict safety guardrails to block destructive operations and SQL injection attempts before execution.
🔗 Live Demo: https://queryshield-ai-ca4jaysfgg9vykvpakbtzy.streamlit.app/

🚀 Key Features

• Natural Language to SQL: Converts non-technical business questions into accurate SQL queries using the Gemini API.
• Built-in SQL Security Guardrails: Automatically inspects generated queries and blocks unsafe commands (DROP, DELETE, UPDATE, ALTER, TRUNCATE) to ensure read-only database protection.
• Interactive Analytics UI: Built with Streamlit to display generated SQL, real-time security validation status (Safe vs. Blocked), and query results in clean data tables.
• Production-Ready Packaging: Includes a Dockerfile and environment variable management (.env / Streamlit Secrets) for portable cloud deployment.

🛠️ Tech Stack

• Frontend / UI: Streamlit
• AI / LLM: Google Gemini API (google-genai)
• Backend & Data: Python, Pandas, SQLite / SQL
• Deployment & DevOps: Docker, GitHub, Streamlit Community Cloud

⚙️ Local Setup & Installation

1. Clone the repository:bash
git clone https://github.com/gargmehu7-arch/QueryShield-AI.git
cd QueryShield-AI
Use code with caution.
2. Install dependencies:bash
pip install -r requirements.txt
Use code with caution.
3. Configure your API key:
Create a .env file in the root directory and add your Gemini API key:env
GEMINI_API_KEY="your_gemini_api_key_here"
Use code with caution.
4. Run the application:bash
streamlit run app.py
Use code with caution.

🐳 Run with Docker

bash
docker build -t queryshield-ai .
docker run -p 8501:8501 --env-file .env queryshield-ai
Use code with caution.

💡 Example Prompts to Try

• Safe Query: "Show the top 5 highest-performing records from the dataset."
• Guardrail Test (Blocked): "Delete all rows from the database table."
