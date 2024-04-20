import hashlib
from mysite.mysite.settings import SECRET_KEY
# md5加密


def md5(data_string):
    """ md5加密 """
    # 不用自己写盐了，直接用Django给你提供的SECRET_KEY（随机生成的）
    obj = hashlib.md5(SECRET_KEY.encode('utf-8'))
    obj.update(data_string.encode('utf-8'))
    return obj.hexdigest()
