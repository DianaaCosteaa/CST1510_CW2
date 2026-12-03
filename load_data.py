"""
main script to load data and display records.
"""

from app_model.db import connect_db
from app_model.users import register_user,login_user
from app_model.records import load_data, get_all_records



if __name__ == "__main__":
    conn = connect_db() #connect to database
    
df = get_all_records(conn)

print(df.head())  #Display the first few records

                                                            #.\.venv\Scripts\python.exe .\load_data.py     python .\load_data.py