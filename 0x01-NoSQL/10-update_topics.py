#!/usr/bin/env python3

"""
    Module to update all docs with a name attribute of
    a given value
"""


def update_topics(mongo_collection, name, topics):
    '''update the given collections'''
    col = mongo_collection
    return col.update_many({'name': name}, {'$set': {'topics': topics}})
