import psycopg2
import os

connection = psycopg2.connect(
    host="terraform-20260128075336878300000001.c4r42su065x2.us-east-1.rds.amazonaws.com",
    database=os.getenv('TF_VAR_DB_NAME'),
    user=os.getenv('TF_VAR_USER_NAME'),
    password=os.getenv('TF_VAR_PASSWORD'),
    port="5432"
)

cursor = connection.cursor()
cursor.execute("SELECT version();")
db_version = cursor.fetchone()
print(f"Connected to - {db_version}")

cursor.close()
connection.close()