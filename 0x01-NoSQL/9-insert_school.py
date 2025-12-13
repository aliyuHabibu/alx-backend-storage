#!/usr/bin/env python3

'''
    Module to insert a doc into a collection
'''


def insert_school(mongo_collection, **kwargs):
    """Return the object after the insertion"""
    return mongo_collection.insert_one(kwargs).inserted_id
