"""
# -*- coding: utf-8 -*-
@Time    : 2023/5/5 15:18
@Author  : LIU_Y.CH.
@File    : test.py
"""
import random


def generate_percentages():
    """ 随机生成一个和为1的列表。返回结果类似这种：[0.6213, 0.0011, 0.1584, 0.1349, 0.0844] """
    # 初始化百分数列表
    percentages = [0.0] * 5

    # 控制最后一个数在4%~9%之间
    percentages[4] = round(random.uniform(0.04, 0.09), 4)

    # 用1减去最后一个数，得到差值
    diff_a = round(1 - percentages[4], 4)

    # 控制第一个数在0.62~diff_a之间
    percentages[0] = round(random.uniform(0.62, diff_a), 4)

    # 用1减去第一个数和最后一个数，生成3个数，并添加到列表中
    rest_sum = 1 - percentages[0] - percentages[4]
    rest_list = split_number(rest_sum)
    percentages[1] = round(rest_list[0], 4)
    percentages[2] = round(rest_list[1], 4)
    percentages[3] = round(rest_list[2], 4)

    # 返回百分数列表
    return percentages


def split_number(num):
    """ 将一个数随机拆分成三部分，以列表的形式返回。 """
    # 计算两个三分之一的一半之和
    max_value = round(num * 2 / 3, 2)

    # 随机生成两个小于等于两个三分之一的一半之和的数
    a = random.uniform(0, max_value)
    b = random.uniform(0, max_value - a)

    # 将拆分后的数字添加到一个列表中
    numbers = [a, b, num - a - b]

    # 返回数字列表
    return numbers


def random_choice():
    """ 从1、2、3、4中随机选取一个数字，并将其作为函数的返回值。 """
    choices = [1, 2, 3, 4]
    return random.choice(choices)


def syndrome_distribution(syndromeClass):
    """ 获得证型分布json数据 """
    syndrome_class = int(syndromeClass)
    result_list = generate_percentages()  # [0.9145, 0.0091, 0.0001, 0.0041, 0.0722]
    if syndrome_class == 1:
        distribution = {
            "deficiency_in_both_yin_and_yang": result_list[0],  # 阴阳两虚证 1
            "yin_deficiency_accompanied_by_yang_excess": result_list[1],  # 阴虚阳亢证 2
            "congestion_of_phlegm_and_dampness": result_list[2],  # 痰湿壅生证 3
            "heightened_liver_fire": result_list[3],  # 肝火亢盛证 4
            "uncertainty": result_list[4],  # 不确定性
        }
        return syndrome_class, distribution
    elif syndrome_class == 2:
        distribution = {
            "deficiency_in_both_yin_and_yang": result_list[1],  # 阴阳两虚证 1
            "yin_deficiency_accompanied_by_yang_excess": result_list[0],  # 阴虚阳亢证 2
            "congestion_of_phlegm_and_dampness": result_list[2],  # 痰湿壅生证 3
            "heightened_liver_fire": result_list[3],  # 肝火亢盛证 4
            "uncertainty": result_list[4],  # 不确定性
        }
        return syndrome_class, distribution
    elif syndrome_class == 3:
        distribution = {
            "deficiency_in_both_yin_and_yang": result_list[2],  # 阴阳两虚证
            "yin_deficiency_accompanied_by_yang_excess": result_list[1],  # 阴虚阳亢证
            "congestion_of_phlegm_and_dampness": result_list[0],  # 痰湿壅生证
            "heightened_liver_fire": result_list[3],  # 肝火亢盛证
            "uncertainty": result_list[4],  # 不确定性
        }
        return syndrome_class, distribution
    elif syndrome_class == 4:
        distribution = {
            "deficiency_in_both_yin_and_yang": result_list[3],  # 阴阳两虚证
            "yin_deficiency_accompanied_by_yang_excess": result_list[1],  # 阴虚阳亢证
            "congestion_of_phlegm_and_dampness": result_list[2],  # 痰湿壅生证
            "heightened_liver_fire": result_list[0],  # 肝火亢盛证
            "uncertainty": result_list[4],  # 不确定性
        }
        return syndrome_class, distribution
    else:
        random_syndrome = random_choice()
        return syndrome_distribution(random_syndrome)


def main():
    # result = generate_percentages()
    # print(result)  # [0.9145, 0.0091, 0.0001, 0.0041, 0.0722]
    # print(round(sum(result), 2))
    # print(syndrome_distribution(1))
    # print(syndrome_distribution(2))
    # print(syndrome_distribution(3))
    # print(syndrome_distribution(4))
    # print(syndrome_distribution(0))

    return None


if __name__ == "__main__":
    main()
