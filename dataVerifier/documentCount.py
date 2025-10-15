import pymongo
from pymongo import MongoClient
from bson import json_util
import json
import hashlib

# DocumentDB connection with proper TLS configuration
clientSource = pymongo.MongoClient(
    "mongodb://gpi:gpi_abcd1234!@gpi-docdb.cluster-c42snm7nf47l.us-east-1.docdb.amazonaws.com:27017/?directConnection=true&retryWrites=false",
    tls=True,
    tlsCAFile="/home/ec2-user/workspace/DocDB/global-bundle.pem",
    tlsAllowInvalidHostnames=False
)

# MongoDB Atlas connection
clientTarget = pymongo.MongoClient("mongodb+srv://gpi:GPi_abcd1234!@samquote7-pl-0.baelt.mongodb.net/?retryWrites=true&w=majority")

dbInput = "samquote"
colInput = [ "quotes", "tasks"]

for coll in colInput:    
    dbSource = clientSource[dbInput]
    dbTarget = clientTarget[dbInput]

    colSource = dbSource[coll]
    colTarget = dbTarget[coll]

    print('-----+-----+-----+-----+-----+-----+-----+-----+-----+-----+-----+-----+-----')
    print(f'Start counting documents on Source Collection: {coll}')
    cursorSource = colSource.count_documents({},hint=[('_id', 1)])
    print(f'Total number of documents: {str(cursorSource)}')

    print(f'Start counting documents on Target Collection: {coll}')
    cursorTarget = colTarget.count_documents({},hint=[('_id', 1)])
    print(f'Total number of documents: {str(cursorTarget)}')