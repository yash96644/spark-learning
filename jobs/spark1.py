from pyspark.sql import SparkSession
spark = SparkSession.builder.appName("test1").getOrCreate()


print("======================")
print(spark)
print(spark.sparkContext.master)
print("=======================")


#docker compose up -d
#docker compose down 
#docker exec -it spark-master /opt/spark/bin/spark-submit --master spark://spark-master:7077 /opt/jobs/spark1.py



