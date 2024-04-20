# coding:utf-8
import pymysql
# 这个文件没有被使用过


def create_table():
    """ 创建表 """
    # 连接本地数据库
    db = pymysql.connect(host='120.53.117.116', user='root', password='87654321', database='mybishe_test', port=3306)
    # 创建游标
    cursor = db.cursor()
    # 如果存在 annotationDataManagement_annotatedData 表，则删除
    cursor.execute("DROP TABLE IF EXISTS annotationDataManagement_annotatedData")

    # 创建表
    sql = """
        create table annotationDataManagement_annotatedData(
        id int(20) primary key auto_increment,
        original_text text(65535) not null,
        create_date date ,
        create_user_id int(20) not null
        );
    """
    try:
        # 执行SQL语句
        cursor.execute(sql)
        print("数据库annotationDataManagement_annotatedData表创建成功")

    except Exception as e:
        print("数据库annotationDataManagement_annotatedData表创建失败：case%s" % e)
    finally:
        # 关闭游标连接
        cursor.close()
        # 关闭数据库连接
        db.close()


def insertData():
    """ 插入数据 """
    # 连接本地数据库
    db = pymysql.connect(host='120.53.117.116', user='root', password='87654321', database='mybishe_test', port=3306)
    # 创建游标
    cursor = db.cursor()
    sql_insert = """
        insert into annotationDataManagement_annotatedData(original_text,create_user_id) 
        values ('，患者3月前因“直肠癌”于在我院于全麻下行直肠癌根治术（DIXON术），手术过程顺利，术后给予抗感染及营养支持治疗，患者恢复好，切口愈合良好。，术后病理示：直肠腺癌（中低度分化），浸润溃疡型，面积3.5*2CM，侵达外膜。两端切线另送“近端”、“远端”及环周底部切除面未查见癌。肠壁一站（10个）、中间组（8个）淋巴结未查见癌。，免疫组化染色示：ERCC1弥漫（+）、TS少部分弱（+）、SYN（-）、CGA（-）。术后查无化疗禁忌后给予3周期化疗，，方案为：奥沙利铂150MG D1，亚叶酸钙0.3G+替加氟1.0G D2-D6，同时给与升白细胞、护肝、止吐、免疫增强治疗，患者副反应轻。院外期间患者一般情况好，无恶心，无腹痛腹胀胀不适，无现患者为行复查及化疗再次来院就诊，门诊以“直肠癌术后”收入院。   近期患者精神可，饮食可，大便正常，小便正常，近期体重无明显变化。',1),
        ('，患者因罹患“胃癌”于2013-10-29在我院予行全麻下胃癌根治术，，术中见：腹腔内腹水，腹膜无转移，肝脏未触及明显转移性灶，肿瘤位于胃体、胃底部，小弯侧偏后壁，约5*4*2CM大小，肿瘤已侵达浆膜外，第1、3组淋巴结肿大，肿瘤尚能活动，经探查决定行全胃切除，空肠J字代胃术。手术顺利，术后积极予相关对症支持治疗；，后病理示：胃底、体小弯侧低分化腺癌，部分为印戒细胞癌图像，蕈伞型，面积5.2*3.5CM，局部侵达粘膜下层，并于少数腺管内查见癌栓。两端切线及另送“近端切线”未查见癌。呈三组（5/13个）淋巴结癌转移。一组（7个）、四组（13个）、五组（1个）、六组（4个）淋巴结未查见癌。，癌组织免疫组化染色示：ERCC1（+）、β-TUBULIN-III（+）、TS（-）、RRM1（-）、TOPOII阳性细胞数约20%、CERBB-2（2+） 。依据患者病情及肿瘤病理与分期继续术后辅助性化疗指征存在，患者及家属拒绝化疗。自术后出院以来，患者一般情况保持良好；无发热，偶有恶心，无呕吐，无反酸、嗳气，无明显进食不适，偶有进食后轻微腹胀，无腹痛。现患者为行进一步复查并必要时适当处理而再来我院就诊，门诊依情以“胃恶性肿瘤术后”收入院。目前患者精神及情绪状态良好，食欲较术前明显减少，饮食可，夜间睡眠后；今8个月体重减轻18KG。',1),
        ('，患者3月余前于我院诊断为“直肠癌”，于2015-10-26在全麻下行腹腔镜直肠癌根治术，，术后病理示：，201518502：（直肠）腺癌（中度分化），浸润溃疡型，体积2.7*2*0.8CM，侵达浆膜。 两端切线及另送“近切线”、“远切线”未查见癌。 肠壁一站（6个）、中间组（3个）、中央组（3个）淋巴结未查见癌。低级别腺管状腺瘤。，免疫组化染色示：TS部分（+）、SYN（-）。，术后病理分期：PT3N0M0，II期，DUKES B。依情2015-11-08.2015-12-09给予奥沙利铂200MG D1+亚叶酸钙0.3G D2-6 +替加氟1G D2-6 静滴，同时辅以镇吐、升血、免疫调节等对症支持治疗。化疗过程总体顺利。现为复查化疗来我院，门诊以“直肠癌术后”收入院。目前患者精神好，食欲及饮食好，夜间睡眠良好，小便正常，大便4-5次/天，基本成形。否认近期明显体重变化。',1)
    """
    try:
        # 执行SQL语句
        cursor.execute(sql_insert)
        db.commit()
    except Exception as e:
        print("数据插入失败：case%s" % e)
    finally:
        # 关闭游标连接
        cursor.close()
        # 关闭数据库连接
        db.close()


# 连接数据库的函数
def myconn():
    # 连接本地数据库
    db = pymysql.connect(host='120.53.117.116', user='root', password='87654321', database='mybishe_test', port=3306)
    return db


def CreateEntity():
    """ 创建实体表 annotationDataManagement_entity """
    db = myconn()  # 连接本地数据库，并返回连接对象
    cursor = db.cursor()  # 创建游标
    # 如果存在 annotationDataManagement_entity 表，则删除
    cursor.execute("DROP TABLE IF EXISTS annotationDataManagement_entity")
    # 创建表
    sql = """
            create table annotationDataManagement_entity(
            id int(20) primary key auto_increment,
            entity varchar(255) not null,
            category varchar(255) not null,
            pos_start int(20) not null,
            pos_end int(20) not null,
            create_date date ,
            create_user_id int(20) not null,
            record_id int(20) not null
            );
        """
    cursor.execute(sql)
    cursor.close()
    db.close()
    print("annotationDataManagement_entity 建表完成")


# annotationDataManagement_entity数据插入
def annotationDataManagement_entity_insertDate():
    """ annotationDataManagement_entity数据插入 """
    db = myconn()
    cursor = db.cursor()
    sql = """
           insert into annotationDataManagement_entity(entity,pos_start,pos_end,category,create_user_id,record_id,create_date) 
           values ('直肠',8,10,'解剖部位',1,10,'2022-03-18 21:02:54.491626'),
           ('直肠癌根治术',21,27,'手术',1,10,'2022-03-18 21:02:54.491626'),
           ('DIXON术',28,34,'手术',1,10,'2022-03-18 21:02:54.491626'),
           ('直肠',78,80,'解剖部位',1,10,'2022-03-18 21:02:54.491626'),
           ('肠壁',139,141,'解剖部位',1,10,'2022-03-18 21:02:54.491626'),
           ('淋巴结',156,159,'解剖部位',1,10,'2022-03-18 21:02:54.491626'),
           ('奥沙利铂',230,234,'药物',1,10,'2022-03-18 21:02:54.491626'),
           ('亚叶酸钙',243,247,'药物',1,10,'2022-03-18 21:02:54.491626'),
           ('替加氟',252,255,'药物',1,10,'2022-03-18 21:02:54.491626'),
           ('肝',276,277,'解剖部位',1,10,'2022-03-18 21:02:54.491626'),
           ('吐',279,280,'独立症状',1,10,'2022-03-18 21:02:54.491626'),
           ('恶心',308,310,'独立症状',1,10,'2022-03-18 21:02:54.491626'),
           ('腹',312,313,'解剖部位',1,10,'2022-03-18 21:02:54.491626'),
           ('痛',313,314,'症状描述',1,10,'2022-03-18 21:02:54.491626'),
           ('腹',314,315,'解剖部位',1,10,'2022-03-18 21:02:54.491626'),
           ('胀',315,316,'症状描述',1,10,'2022-03-18 21:02:54.491626'),
           ('胀',316,317,'症状描述',1,10,'2022-03-18 21:02:54.491626'),
           ('不适',317,319,'症状描述',1,10,'2022-03-18 21:02:54.491626'),
           ('直肠',342,344,'解剖部位',1,10,'2022-03-18 21:02:54.491626')
       """
    try:
        # 执行SQL语句
        cursor.execute(sql)
        db.commit()
    except Exception as e:
        print("数据插入失败：case%s" % e)
    finally:
        # 关闭游标连接
        cursor.close()
        # 关闭数据库连接
        db.close()


def create_model_modellist():
    """ 创建模型列表 modellist """
    db = myconn()
    cursor = db.cursor()
    # 如果存在表，则删除
    cursor.execute("DROP TABLE IF EXISTS model_modellist")
    # 创建表
    sql = """
            create table model_modellist(
            id int(20) primary key auto_increment,
            model_name varchar(255) not null,
            is_active int(20) not null,
            created_time date ,
            add_user_id int(20) not null
            );
        """
    cursor.execute(sql)
    cursor.close()
    db.close()
    print("建表完成")


# 数据插入
def model_modellist_insertDate():
    """ 模型列表插入数据 """
    db = myconn()
    cursor = db.cursor()
    sql = """
           insert into model_modellist(model_name,is_active,created_time,add_user_id) 
           values ('DS',0,'2022-03-18 21:02:54.491626',1),
            ('DS-Pseudo',0,'2022-03-18 21:02:54.491626',1),
           ('TMSCH',0,'2022-03-18 21:02:54.491626',1)
          
          """
    try:
        # 执行SQL语句
        cursor.execute(sql)
        db.commit()
    except Exception as e:
        print("数据插入失败：case%s" % e)
    finally:
        # 关闭游标连接
        cursor.close()
        # 关闭数据库连接
        db.close()


# 模型结果建表
def create_model_modeltrainresult():
    """ 模型训练结果建表 """
    db = myconn()
    cursor = db.cursor()
    # 如果存在表，则删除
    cursor.execute("DROP TABLE IF EXISTS model_modeltrainresult")
    # 创建表
    sql = """
            create table model_modeltrainresult(
            id int(20) primary key auto_increment,
            model_name varchar(255) not null,
            model_params varchar(255) not null,
            is_trained int(11) not null,
            model_train_result varchar(255),
            created_time date ,
            add_user_id int(20) not null
            );
        """
    cursor.execute(sql)
    cursor.close()
    db.close()
    print("模型训练结果建表完成")


def main():
    # create_table()#创建annotationDataManagement_annotatedData
    # insertData() #插入annotationDataManagement_annotatedData表的数据
    # entity表
    # CreateEntity()#建表
    # annotationDataManagement_entity_insertDate()
    # 创建model_modellist
    # create_model_modellist()
    # model_modellist_insertDate()
    # 创建训练结果表
    create_model_modeltrainresult()


if __name__ == "__main__":
    main()
