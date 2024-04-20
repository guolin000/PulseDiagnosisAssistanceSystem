"""
# -*- coding: utf-8 -*-
@Time    : 2023/4/23 00:59
@Author  : LIU_Y.CH.
@File    : _utils_test.py
"""
import csv
file_path = 'originalDataset.csv'
with open(file_path, 'r', encoding='utf-8') as f:
    # 读取csv文件，并将其中的数据保存在data列表中
    reader = csv.reader(f)
    data = []
    for row in reader:
        data.append(row)
    print(len(data))  # 4598 包含了第一行标题

print(data[0])
print(data[1])
print(data[2])
print(len(data))

