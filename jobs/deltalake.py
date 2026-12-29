#issue was mounting they master and worker path vplumnes saving it to they volumne path then staredted this 
#Configured a shared Docker volume (delta-data) across Spark Master and both Worker containers to ensure consistent Delta Lake storage access.

from pyspark.sql import SparkSession , Row
from pyspark.sql import functions as f
spark = SparkSession.builder.appName("deltalake").getOrCreate()
spark.sparkContext.setLogLevel("warn")

table_path = '/data/delta/my_table_volume'
demo_path = '/data/delta/demo_table_test'

print("======================XXXXXXXXXXXXXXXXXXXXXXXX====================================")

data = [Row(id=1, name='Alice', age=25),
        Row(id=2, name='Bob', age=30),  
        Row(id=3, name='Charlie', age=35)]

df = spark.createDataFrame(data)
# df.show()


df.write.format("delta").mode("overwrite").save(demo_path)

# print("initial delta table created")

#reading table 
delta_df = spark.read.format("delta").load(demo_path)
# delta_df.show()


# writing into main table 

df.write.format("delta").mode("overwrite").save(table_path)

# spark check history 
# spark.sql(f"""
# describe history delta.`{table_path}`""").show(truncate=False)


# creating dataframe with new columne 
data = [Row(id = 7 , name = 'tom') , Row(id= 12 , name="hello")]

df = spark.createDataFrame(data).withColumn("country", f.lit("india"))
# df.show()?

# appending with schema
# df.write.format('delta').mode('append').option('mergeSchema' , True).save(table_path)
df.write.format('delta') \
    .mode('append') \
    .option('mergeSchema', True) \
    .save(table_path)

result_df = spark.read.format('delta').load(table_path)

# result_df.show()


# creating another dataframe 

data = [Row(id=11 , name ='tommmm') ,Row(id=14 , name='jerrryyy') , Row(id=12 , name="japaasds")]

df = spark.createDataFrame(data).withColumn("cncode"  , f.lit('ind'))

df.show()

# cheching history 
spark.sql(f"""
describe history delta.`{table_path}`""").show(truncate=False)

#restore data version 1 
spark.sql(f"""
RESTORE TABLEt delta.`{table_path}`""")

print("+====== restore to version 1 ================")

spark.sql(f"""select * from delta.`{table_path}`""").show()

# creating merge source dataframe
data = [Row(id=11 ,name='yash' , age= 31) , Row(id=1 , name='ramesh' , age = 10)]
df = spark.createDataFrame(data)
df.show()

#creating temporary view
df.createOrReplaceTempView('update')

# merging into delta table 

merge_sql = f"""
merge into delta.`{table_path}` as t 
using update as s 
on t.id = s.id 

when matched then 
update set 
t.name = s.name 
t.age = s.age 
when not matched then 
insert(id , name , age)
values(s.id , s.name ,s.age )
"""

spark.sql(merge_sql)

# final data 
result_df = spark.read.format('delta').load(table_path)
