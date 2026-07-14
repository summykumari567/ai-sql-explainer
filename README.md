# 🗄️ AI SQL Explainer

AI SQL Explainer is a web application built using **Python**, **Streamlit**, and the **OpenAI API** that helps developers, students, and database professionals understand SQL queries in plain English.

Users can paste any SQL query into the application, and the AI provides a detailed explanation, including the purpose of the query, step-by-step breakdown, SQL clauses used, expected output, and basic performance recommendations.

This tool is ideal for learning SQL, debugging queries, preparing for technical interviews, and improving database knowledge.

---

# 🚀 Features

* AI-powered SQL query explanation
* Step-by-step query breakdown
* Explains SQL clauses
* Shows expected query output
* Provides basic performance tips
* Beginner-friendly explanations
* Clean and responsive Streamlit interface

---

# 📂 Project Structure

```text id="81wp4e"
ai-sql-explainer/
│
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
├── .env.example
│
├── src/
│   ├── generator.py
│   └── prompts.py
│
└── screenshots/
    └── demo.png
```

---

# 🛠️ Tech Stack

* Python
* Streamlit
* OpenAI API
* python-dotenv

---

# 📋 Prerequisites

Before running the application, ensure you have:

* Python 3.9 or above
* OpenAI API Key
* Git (optional)

---

# ⚙️ Installation

## Clone Repository

```bash id="m8s3kj"
git clone https://github.com/summykumari567/ai-sql-explainer.git

cd ai-sql-explainer
```

## Create Virtual Environment

### Windows

```bash id="l3z8qt"
python -m venv venv
venv\Scripts\activate
```

### macOS/Linux

```bash id="f4x7pu"
python3 -m venv venv
source venv/bin/activate
```

## Install Dependencies

```bash id="j1n2bd"
pip install -r requirements.txt
```

---

# 🔑 Configure API Key

Create a `.env` file in the project root directory.

```env id="u8m7e5"
OPENAI_API_KEY=your_openai_api_key
```

---

# ▶️ Run the Application

```bash id="d6v3tx"
streamlit run app.py
```

Open your browser:

```text id="r9k5bz"
http://localhost:8501
```

---

# 💻 How to Use

1. Paste any SQL query into the input box.
2. Click **Explain SQL Query**.
3. Review the AI-generated explanation.
4. Learn the purpose, SQL clauses, expected output, and optimization tips.

---

# 📌 Example Input

```sql id="y3n4cv"
SELECT department, COUNT(*) AS employee_count
FROM employees
WHERE salary > 50000
GROUP BY department
ORDER BY employee_count DESC;
```

---

# 📌 Example Output

```text id="w2f7hn"
Purpose:
Retrieve the number of employees in each department whose salary is greater than 50,000.

Step-by-Step Explanation:
- Filters employees with salary above 50,000.
- Groups the results by department.
- Counts employees in each department.
- Sorts departments by employee count in descending order.

SQL Clauses Used:
- SELECT
- FROM
- WHERE
- GROUP BY
- ORDER BY

Expected Output:
A table showing each department and the number of employees earning more than 50,000.

Performance Tip:
Create an index on the salary and department columns to improve query performance.
```

---

# 📸 Screenshot

Save your application screenshot inside:

```text id="w5n8ab"
screenshots/demo.png
```

Display it using:

```markdown id="q1r9dk"
![Application Screenshot](screenshots/demo.png)
```

---

# 🔮 Future Enhancements

* SQL optimization suggestions
* SQL query formatter
* SQL syntax validation
* Support for MySQL, PostgreSQL, SQL Server, and Oracle
* Execution plan explanation
* Export explanation to PDF
* Copy explanation to clipboard

---

# 🤝 Contributing

Contributions are welcome.

1. Fork the repository.
2. Create a feature branch.
3. Commit your changes.
4. Push your branch.
5. Open a Pull Request.

---

# 👩‍💻 Author

**Summy Kumari**

GitHub: https://github.com/summykumari567

---

# 📄 License

This project is licensed under the MIT License.

---

# ⭐ Support

If you found this project useful, please consider giving it a ⭐ on GitHub. Your support helps improve future AI projects.
