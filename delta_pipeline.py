import os



os.environ["HADOOP_HOME"] = r"C:\hadoop"


os.environ["PATH"] += os.pathsep + r"C:\hadoop\bin"


os.environ["PYSPARK_PYTHON"] = r"C:\Users\Lenovo\AppData\Local\Programs\Python\Python310\python.exe"
os.environ["PYSPARK_DRIVER_PYTHON"] = r"C:\Users\Lenovo\AppData\Local\Programs\Python\Python310\python.exe"


from pyspark.sql import SparkSession
from delta import configure_spark_with_delta_pip
from faker import Faker
import pandas as pd
import time



builder = SparkSession.builder \
    .appName("DeltaPipeline") \
    .master("local[*]") \
    .config("spark.sql.extensions", "io.delta.sql.DeltaSparkSessionExtension") \
    .config("spark.sql.catalog.spark_catalog", "org.apache.spark.sql.delta.catalog.DeltaCatalog")

spark = configure_spark_with_delta_pip(builder).getOrCreate()


delta_table_path = "delta_table"


fake = Faker()
data = [{"name": fake.name(), "email": fake.email(), "address": fake.address()} for _ in range(5)]
pdf = pd.DataFrame(data)
df = spark.createDataFrame(pdf)




for i in range(3):  
    data = [{"name": fake.name(), "email": fake.email(), "address": fake.address()} for _ in range(3)]
    pdf = pd.DataFrame(data)
    df = spark.createDataFrame(pdf)

    df.write.format("delta").mode("append").save(delta_table_path)
    print(f" Appended batch {i + 1}")
    time.sleep(5)  



df_read = spark.read.format("delta").load(delta_table_path)
df_read.show()

from delta.tables import DeltaTable


delta_table = DeltaTable.forPath(spark, delta_table_path)


print("\n Delta Table Version History:")
delta_table.history().show(truncate=False)

print("\n Reading Delta table at version 0:")
df_version_0 = spark.read.format("delta") \
    .option("versionAsOf", 0) \
    .load(delta_table_path)
df_version_0.show()

import yagmail


sender_email = "sanyamworks98@gmail.com"        
sender_password = "fzptymutumexpmzv"        
receiver_email = "sanyamjain9875@gmail.com"  


html_summary = df_read.toPandas().to_html(index=False)


yag = yagmail.SMTP(user=sender_email, password=sender_password)
yag.send(
    to=receiver_email,
    subject="Delta Pipeline Summary",
    contents=[
        "Hi,\n\nHere is your Delta Lake data summary:",
        html_summary
    ]
)

print("Email sent successfully!")


