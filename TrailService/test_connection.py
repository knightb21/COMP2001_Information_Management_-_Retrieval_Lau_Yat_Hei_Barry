import pyodbc

try:
    conn = pyodbc.connect(
        'DRIVER={ODBC Driver 18 for SQL Server};'
        'SERVER=dist-6-505.uopnet.plymouth.ac.uk;'
        'DATABASE=COMP2001_HK_YLau;'
        'UID=HK_YLau;'
        'PWD=16kG8aIg;'
        'Encrypt=no;'   # important for Driver 18 if server doesn’t support encryption
    )
    print("✅ Connection successful!")
except Exception as e:
    print("❌ Connection failed:", e)