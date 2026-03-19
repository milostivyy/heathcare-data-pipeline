import sqlite3
def run_queries():
    conn=sqlite3.connect("healthcare.db")
    cursor=conn.cursor()
    queries={"Total Patients":"SELECT COUNT(*) FROM patients",
             "Average Billing":"SELECT AVG(billing_amount) FROM patients",
             "Patients per Disease":"SELECT disease,COUNT(*) FROM patients GROUP BY disease"
             }
    for name,query in queries.items():
        result=cursor.execute(query).fetchall()
        print(f"{name}:{result}")
    conn.close()