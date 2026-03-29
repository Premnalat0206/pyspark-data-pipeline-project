import requests

def fetch_api_data(spark):
    url = "https://jsonplaceholder.typicode.com/posts"
    
    response = requests.get(url)
    data = response.json()

    df = spark.createDataFrame(data)

    return df