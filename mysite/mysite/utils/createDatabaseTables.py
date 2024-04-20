"""
# -*- coding: utf-8 -*-
@Time    : 2023/4/22 22:37
@Author  : LIU_Y.CH.
@File    : createDatabaseTables.py
本文件用于创建mysql数据库表，就不用Django里的ModelForm创建了。
直接先执行这个文件就行！
"""
import csv
import json
import datetime
from connectToDatabase import connect_database
from generatePatient import randomly_generate_patient_information

# 患者病例数据模板(定义一个带有默认值的JSON对象)
patient_case_data = {
    "name": "John",
    "age": 30,
    "gender": 1,
    "symptoms": [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23],
    "history": [0, 1, 2, 3],
    "tongue": [0, 1, 2, 3, 4, 5, 6, 7],
    "examination": [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
}


def create_hypertension_case_data_table():
    """ 创建高血压病例数据表 """
    db = connect_database()  # 连接数据库，并返回连接对象
    cursor = db.cursor()  # 创建游标
    # 如果存在 hypertension_case_data 表，则删除
    cursor.execute("DROP TABLE IF EXISTS hypertension_case_data")
    # 创建表(包括 病例ID、临床诊疗信息、证型类别默认为0、创建时间、创建者ID 字段，临床诊疗信息使用JSON格式存储)
    sql = """
        create table hypertension_case_data(
        id int(20) primary key auto_increment,
        clinical_diagnosis_and_treatment_information json not null,
        syndrome_class int(20) not null default 0,
        create_date date,
        create_user_id int(20) not null
        );
    """
    try:
        cursor.execute(sql)  # 执行SQL语句
        print("数据库 高血压病例数据表 创建成功")

    except Exception as e:
        print("数据库 高血压病例数据表 创建失败：case%s" % e)
    finally:
        cursor.close()  # 关闭游标连接
        db.close()  # 关闭数据库连接
    pass


def insert_raw_data():
    """ 插入原始病例数据4597条，到数据库的高血压病例数据表 """
    db = connect_database()  # 连接数据库，并返回连接对象
    if db is None:
        print("连接数据库失败")
    cursor = db.cursor()  # 创建游标
    if cursor is None:
        print("cursor is None")

    # 创建临床诊疗json数据，传入返回json格式
    # 读取csv文件，取其中的数据(相对路径)
    file_path = 'originalDataset.csv'
    with open(file_path, 'r', encoding='utf-8') as f:
        # 读取csv文件，并将其中的数据保存在data1列表中
        reader = csv.reader(f)
        data1 = []
        for row in reader:
            data1.append(row)
    for i in range(1, len(data1)):
        # 数据量很多，等很久
        patient_case_data["name"], patient_case_data["age"] = randomly_generate_patient_information()
        patient_case_data["gender"] = data1[i][1]
        patient_case_data["symptoms"] = data1[i][3:27]
        patient_case_data["history"] = data1[i][27:31]
        patient_case_data["tongue"] = data1[i][31:39]
        patient_case_data["examination"] = data1[i][39:]
        hypertension_case_data_json_str = json.dumps(patient_case_data, indent=4)  # 将 json 数据转换成字符串
        # print(hypertension_case_data_json_str)
        # 获取当前日期
        today = datetime.datetime.today()
        date_str = today.strftime('%Y-%m-%d')
        today_date = datetime.datetime.strptime(date_str, '%Y-%m-%d').date()

        # 开始构建sql插入语句
        sql_insert = """
                   insert into hypertension_case_data
                   (clinical_diagnosis_and_treatment_information,syndrome_class,create_date,create_user_id) 
                   values (%s, %s, %s, %s)
                   """
        try:
            # 执行SQL语句
            cursor.execute(sql_insert, (hypertension_case_data_json_str, data1[i][2], today_date, 1))
            db.commit()
        except Exception as e:
            print("数据插入失败：case%s" % e)
    cursor.close()  # 关闭游标连接
    db.close()  # 关闭数据库连接


def create_model_list_lyc_and_insert():
    """ 创建模型列表 model_list_lyc,同时插入3个初始模型 """
    db = connect_database()
    cursor = db.cursor()
    # 如果存在表，则删除
    cursor.execute("DROP TABLE IF EXISTS model_list_lyc")
    # 创建表
    sql = """
            create table model_list_lyc(
            id int(20) primary key auto_increment,
            model_name varchar(255) not null,
            is_active int(20) not null,
            created_time date ,
            add_user_id int(20) not null
            );
        """
    cursor.execute(sql)

    sql_insert = """
           insert into model_list_lyc(model_name,is_active,created_time,add_user_id) 
           values ('DS',0,'2022-03-18 21:02:54.491626',1),
                  ('DS-Pseudo',0,'2022-03-18 21:02:54.491626',1),
                  ('TMSCH',0,'2022-03-18 21:02:54.491626',1)
          """
    try:
        # 执行SQL语句
        cursor.execute(sql_insert)
        db.commit()
    except Exception as e:
        print("数据插入失败：case%s" % e)
    cursor.close()
    db.close()


def create_model_train_result_lyc():
    """ 模型训练结果建表 """
    db = connect_database()
    cursor = db.cursor()
    # 如果存在表，则删除
    cursor.execute("DROP TABLE IF EXISTS model_train_result_lyc")
    # 创建表
    sql = """
            create table model_train_result_lyc(
            id int(20) primary key auto_increment,
            model_name varchar(255) not null,
            model_params varchar(255) not null,
            is_trained int(11) not null,
            model_train_result varchar(10922),
            created_time date ,
            add_user_id int(20) not null
            );
        """
    cursor.execute(sql)

    with open('trainResult_1.txt', 'r') as file:
        content = file.read()
        length = len(content)
        content = content[:length // 3]

    sql_insert = """
           insert into model_train_result_lyc
                  (model_name, model_params, is_trained, model_train_result, created_time, add_user_id) 
           values 
                  ('DS', 'batch_size:64 epoch:30 lr:0.01', 1, %s, '2022-03-18 21:02:54.491626', 1),
                  ('DS-Pseudo', 'batch_size:64 epoch:30 lr:0.01', 1, %s, '2022-03-18 21:02:54.491626', 1),
                  ('TMSCH', 'batch_size:64 epoch:30 lr:0.01', 1, %s, '2022-03-18 21:02:54.491626', 1)
          """

    try:
        # 执行SQL语句
        cursor.execute(sql_insert, (content, content, content))
        db.commit()
    except Exception as e:
        print("数据插入失败：case%s" % e)
    cursor.close()
    db.close()


def create_syndrome_diagnosis_table_lyc():
    """ 创建证型诊断表 """
    cursor = connect_database().cursor()  # 连接数据库
    # 如果存在表，则删除
    cursor.execute("DROP TABLE IF EXISTS syndrome_diagnosis_table_lyc")
    # 创建表
    sql = """
            create table syndrome_diagnosis_table_lyc(
            id int(20) primary key auto_increment,
            syndrome varchar(255) not null,
            created_time date ,
            record_id int(20) not null,
            add_user_id int(20) not null
            );
        """
    try:
        cursor.execute(sql)
        connect_database().commit()  # 提交事务
    except Exception as e:
        connect_database().rollback()  # 回滚事务
        print(e)
    finally:
        cursor.close()  # 关闭游标
        connect_database().close()  # 关闭数据库连接


def insert_diagnostic_result():
    """ 插入原始病例数据4597条的诊断结果，到数据库的证型诊断表 """
    pass


def create_syndrome_prediction_result_table():
    """ 创建 证型预测结果表 syndrome_prediction_result_table """
    db = connect_database()  # 连接数据库，并返回连接对象
    cursor = db.cursor()  # 创建游标
    # 如果存在 syndrome_prediction_result_table 表，则删除
    cursor.execute("DROP TABLE IF EXISTS syndrome_prediction_result_table")
    # 创建表(包括 病例ID、临床诊疗信息、证型类别默认为0、创建时间、创建者ID 字段，临床诊疗信息使用JSON格式存储)
    create_sql = """
        CREATE TABLE  syndrome_prediction_result_table(
        `id` int unsigned NOT NULL AUTO_INCREMENT,
        `case_id` int NULL DEFAULT NULL,
        `syndrome_prediction_class` int NULL DEFAULT NULL,
        `DS_result` json NULL DEFAULT NULL,
        `DS_pseudo_result` json NULL DEFAULT NULL,
        `TMSCH_result` json NULL DEFAULT NULL,
        `create_thisId_date` date DEFAULT NULL,
        `update_thisId_date` date DEFAULT NULL,
        PRIMARY KEY (`id`));
    """
    try:
        cursor.execute(create_sql)  # 执行SQL语句
        print("数据库 syndrome_prediction_result_table 创建成功")

    except Exception as e:
        print("数据库 syndrome_prediction_result_table 创建失败：case%s" % e)
    finally:
        cursor.close()  # 关闭游标连接
        db.close()  # 关闭数据库连接


def main():
    create_hypertension_case_data_table()  # 已创建了 高血压病例数据表 hypertension_case_data
    insert_raw_data()  # 插入数据到hypertension_case_data_table
    create_model_list_lyc_and_insert()  # 新建模型列表并插入
    create_model_train_result_lyc()  # 已经搞好
    create_syndrome_diagnosis_table_lyc()
    create_syndrome_prediction_result_table()
    pass


if __name__ == "__main__":
    main()
