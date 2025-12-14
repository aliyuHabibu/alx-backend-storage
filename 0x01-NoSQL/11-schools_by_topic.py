#!/usr/bin/env python3

'''
    Module to list out schools with some specified
    topics
'''


def schools_by_topic(mongo_collection, topic):
    '''find school with the given topic'''
    return mogno_collection.find({'topic': {'$in': [topic]}})
