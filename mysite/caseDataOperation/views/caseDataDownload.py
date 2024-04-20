"""
# -*- coding: utf-8 -*-
@Time    : 2023/4/24 00:04
@Author  : LIU_Y.CH.
@File    : caseDataDownload.py
病例数据下载
"""

from mysite.mysite.utils.connectToDatabase import connect_database
import xlwt
import datetime
from django.http import HttpResponse
from io import BytesIO

# excel表病例表标题
case_header = ['病例编号', '临床诊疗数据', '创建时间', '创建人']


def case_download(request):
    """ 病例数据下载 """
    # 准备生成excel
    now = datetime.datetime.now()
    timestamp = now.strftime('%Y-%m-%d_%H-%M-%S')
    excel_filename = '病例数据表_{}.xls'.format(timestamp)
    workbook = xlwt.Workbook(encoding='utf-8')
    sheet = workbook.add_sheet('Sheet1', cell_overwrite_ok=True)
    for idx in range(len(case_header)):  # 制作第一行：表标题
        sheet.write(0, idx, str(case_header[idx]))
    # 接着从数据库中逐条读取病例，逐条处理每条记录，获取该病历的信息，并将其写入到工作表的相应单元格中。
    db = connect_database()
    cursor = db.cursor()  # 连接数据库
    query_sql = """
        select * from hypertension_case_data
    """
    try:
        cursor.execute(query_sql)
    except Exception as e:
        db.rollback()  # 回滚事务
        print(e)
    # 不需要提交事务。
    # 在查询数据时，不会涉及到数据的修改操作，因此不需要使用事务。事务一般在进行数据的修改、删除、更新等操作时才需要使用。
    while True:
        records = cursor.fetchone()  # 使用 fetchone() 方法来逐条获取查询结果。防止爆内存
        if not records:
            break
        for item in range(len(records)):
            sheet.write(item + 1, 0, records[item]["id"])
            sheet.write(item + 1, 1, records[item]["clinical_diagnosis_and_treatment_information"])
            sheet.write(item + 1, 2, records[item]["syndrome_class"])
            sheet.write(item + 1, 3, records[item]["create_date"])
            sheet.write(item + 1, 4, records[item]["create_user_id"])
    cursor.close()  # 关闭游标
    db.close()  # 关闭数据库连接
    # 返回文件给用户，用户操作浏览器对话框保存文件
    sio = BytesIO()
    workbook.save(sio)
    sio.seek(0)
    # http响应头告知浏览器，返回excel
    # 代码将生成的 Excel 文件写入内存流中，并通过 HttpResponse 对象将该 Excel 文件返回给用户，以供用户保存和下载。
    response = HttpResponse(content_type='application/vnd.ms-excel')
    response['Content-Disposition'] = 'attachment; filename={}'.format(excel_filename)
    # 响应体
    response.write(sio.getvalue())
    return response
