def get_prompt(sql_query):

    return f"""
Explain the following SQL query.

SQL Query:

{sql_query}

Provide:

1. Overall Purpose
2. Step-by-Step Explanation
3. SQL Clauses Used
4. Expected Output
5. Performance Tips

Explain in simple language suitable for beginners.
"""