import sqlite3
import boto3

def load_to_sql(df, db_name="sales.db"):
    try:
        conn = sqlite3.connect(db_name)
        df.to_sql("sales_data", conn, if_exists="replace", index=False)
        conn.close()
        print("Data loaded into SQL successfully")
    except Exception as e:
        print("Error in loading:", e)
def upload_to_s3(file_name, bucket, object_name):
    s3 = boto3.client('s3')
    s3.upload_file(file_name, bucket, object_name)
    print("Uploaded to S3")