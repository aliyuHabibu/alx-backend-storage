#!/usr/bin/env python3

"""
    Module to connect to a mongo server and get
    id and name from the collection of a specified database
"""


def list_all(mongo_collection):
    """return the docs objects"""
    return mongo_collection.find()
