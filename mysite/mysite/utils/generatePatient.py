"""
# -*- coding: utf-8 -*-
@Time    : 2023/4/22 23:38
@Author  : LIU_Y.CH.
@File    : generatePatient.py
随机生成一个患者信息(name、age)
"""
import random
from faker import Faker
from encrypt import md5


def randomly_generate_patient_information():
    """ 随机生成一个患者信息(name、age) """
    # 制作中/英文名字
    result = random.choice(['zh_CN', 'en_US'])
    faker = Faker(locale=result)  # 初始化 Faker 对象
    name = faker.name()  # 生成随机中/英文名字

    # 制作年龄(生成数在30～90，但大概率是60～80)
    if random.random() < 0.7:
        num = random.randint(60, 80)
    else:
        num = random.randint(30, 90)
    # 返回结果(name经md5加密)
    return md5(name), num
