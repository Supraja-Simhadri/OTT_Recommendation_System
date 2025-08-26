# train_als_model.py
from pyspark.ml.recommendation import ALS
from pyspark.sql import SparkSession

spark = SparkSession.builder.appName("OTT_ALS_Model").getOrCreate()
data = spark.read.csv("data/sample_logs.csv", header=True, inferSchema=True)

als = ALS(userCol="user_id", itemCol="content_id", ratingCol="rating", coldStartStrategy="drop")
model = als.fit(data)
recommendations = model.recommendForAllUsers(10)
recommendations.show()
