from pyspark.sql import SparkSession
from pyspark.sql import functions as f

spark = SparkSession.builder.appName("Spark2").getOrCreate()

# Read CSV
df = spark.read.option("header", True).option("inferSchema", True).csv("/opt/jobs/assists/sparkfile1.csv")



print("=========================xxxxxxxxxxxxxxxx=======================================")
# Show data
# df.show()

# Print schema
# df.printSchema()

#select column 
# df.select('id' , 'name' , 'age').show()

#filtering data using filter and where conditon
# df1 = df.filter(f.col("age") > 30).show()
# df1 = df.where(f.col("name") == 'Neha').show()

# column name change 
# df1 = df.withColumnRenamed('name' , 'newName'+"all are new here").show()

#column name typecast
# df1 = df.withColumn('newAge' , f.col('age')+5).show()

#counting no of rows 
# df.count()
# total_rows = df.count()
# print("Total rows:", total_rows)

#grouby for each age 
# df.groupBy("age").count().show()


# Select columns
# df2 = df.select("id", "name", "age", "timestamp")

# df2.show()

# spark.stop()