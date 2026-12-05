
from pyspark.sql import SparkSession

def get_sparkSession():
    spark=SparkSession.builder.appName("MyApp").getOrCreate()
    
def loadData():
    print("inside the loadDatas")