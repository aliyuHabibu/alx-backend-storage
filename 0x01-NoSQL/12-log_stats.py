#!/usr/bin/env python3
"""
    Module to access log files stored in mongodb
    and parse them.
"""

# Importing dependencies
from pymongo import MongoClient

if __name__ == "__main__":
    client = MongoClient("mongodb://127.0.0.1:27017")
    nginx_col = client.logs.nginx
    print(f"""{nginx_col.count_documents({})} logs
    Methods:
        method GET: {nginx_col.count_documents({"method":"GET"})}
        method GET: {nginx_col.count_documents({"method":"POST"})}
        method GET: {nginx_col.count_documents({"method":"PUT"})}
        method GET: {nginx_col.count_documents({"method":"PATCH"})}
        method GET: {nginx_col.count_documents({"method":"DELETE"})}
        {nginx_col.count_documents({"path":"/status"})} status check""")
