"""
# -*- coding: utf-8 -*-
@Time    : 2023/4/24 17:48
@Author  : LIU_Y.CH.
@File    : _views_test.py
"""
from mysite.caseDataOperation.utils.connectToDatabase import connect_database


def connect_databases_test():
    # 接着从数据库中逐条读取病例，逐条处理每条记录，获取该病历的信息，并将其写入到工作表的相应单元格中。
    cursor = connect_database().cursor()  # 连接数据库
    query_sql = """
        select * from hypertension_case_data
    """
    try:
        cursor.execute(query_sql)
    except Exception as e:
        connect_database().rollback()  # 回滚事务
        print(e)
    # 不需要提交事务。
    # 在查询数据时，不会涉及到数据的修改操作，因此不需要使用事务。事务一般在进行数据的修改、删除、更新等操作时才需要使用。
    while True:
        records = cursor.fetchone()  # 使用 fetchone() 方法来逐条获取查询结果。防止爆内存
        if not records:
            break
        print(records)
    cursor.close()  # 关闭游标
    connect_database().close()  # 关闭数据库连接


connect_databases_test()
# 使用以下代码检查数据库连接：
# try:
#     connection.ensure_connection()
#     print('Database connection successful.')
# except Exception as e:
#     print('Database connection failed: %s' % str(e))
