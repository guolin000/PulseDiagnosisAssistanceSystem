"""
# -*- coding: utf-8 -*-
@Time    : 2023/4/24 23:51
@Author  : LIU_Y.CH.
@File    : connectToDatabase.py
连接数据库
"""
import pymysql


def connect_database():
    """ 连接数据库 """
    # 连接外地数据库(记得替换连接参数)
    # db = pymysql.connect(host='xxx.xx.xxx.xxx', user='root', password='*x#-*#^c', database='database_name', port=3306)
    # 连接本地数据库(记得替换连接参数)
    db = pymysql.connect(host='localhost', user='root', password='123456', database='mybishe', port=3306)
    # print("成功连接到mybishe数据库")
    return db
