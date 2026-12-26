from pymongo.mongo_client import MongoClient
import pandas as pd
import json

#url
uri="mongodb+srv://aditisharmaas307_db_user:dewang@cluster0.fzq4k4u.mongodb.net/"

#create a new client and connectt to server
client = MongoClient(uri)

#create database name and collection name
DATABASE_NAME="sensorproject"
COLLECTION_NAME='wafer_db'

df = pd.read_csv("/Users/aditisharma/Downloads/sensorproject/notebooks/wafer_23012020_041211.csv")

df = df.drop(columns=["Unnamed: 0"], errors="ignore")

json_record=list(json.loads(df.T.to_json()).values())

client[DATABASE_NAME][COLLECTION_NAME].insert_many(json_record)