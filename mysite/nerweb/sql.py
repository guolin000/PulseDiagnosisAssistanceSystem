import pymysql
def create_table():
    #连接本地数据库
    db = pymysql.connect(host='localhost', user='root', password='111111', database='mybishe', port=3306)
    #创建游标
    cursor = db.cursor()
    #如果存在student表，则删除
    cursor.execute("DROP TABLE IF EXISTS entity")

    #创建表
    sql = """
        create table entity(
        id int primary key auto_increment,
        entity_name varchar(50) not null,
        annotation_type varchar(50) DEFAULT 0,
        entity_type varchar(50) not null
        );
    """
    try:
        # 执行SQL语句
        cursor.execute(sql)
        print("创建数据库成功")

    except Exception as e:
        print("创建数据库失败：case%s"%e)
    finally:
        #关闭游标连接
        cursor.close()
        # 关闭数据库连接
        db.close()
def insertData():
    #连接本地数据库
    db = pymysql.connect(host='localhost', user='root', password='111111', database='mybishe', port=3306)
    #创建游标
    cursor = db.cursor()
    sql_insert = """
        insert into entity(id,entity_name,annotation_type,entity_type) 
        values (3,'直肠癌','0','疾病和诊断');
    """
    try:
        # 执行SQL语句
        cursor.execute(sql_insert)
        db.commit()
    except Exception as e:
        print("数据插入失败：case%s"%e)
    finally:
        #关闭游标连接
        cursor.close()
        # 关闭数据库连接
        db.close()
def main():
    # create_table()
    insertData()

if __name__ == "__main__":
    main()
