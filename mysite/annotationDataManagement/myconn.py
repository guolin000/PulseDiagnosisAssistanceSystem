import pymysql  # 引入pymysql模块


# 这个文件没有被使用

def myconn():  # 定义数据库连接函数
    """ 连接本地数据库，并返回连接对象 """
    db = pymysql.connect(host='120.53.117.116', user='root', password='87654321', database='mybishe_test', port=3306)
    print("成功连接到数据库")
    # 使用 cursor() 方法创建一个游标对象 cursor
    cursor = db.cursor()
    # 执行 SQL 查询语句
    cursor.execute("SHOW TABLES;")
    # 获取所有表名
    tables = cursor.fetchall()
    # 打印表名
    for table in tables:
        print(table[0])
    # 关闭游标和连接
    cursor.close()
    db.close()

    return db


# myconn()

""" 返回连接对象，以供其他函数或模块使用。 """
