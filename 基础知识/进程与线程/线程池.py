"""
@Author: 匿名用户
@Date: 2026/12/15 19:17
@Desc: 线程池
"""
from concurrent.futures import ThreadPoolExecutor

def sum_js():
    sum = 0
    for n in range(1, 101, 2):
        sum += n
    return sum
def sum_os():
    sum = 0
    for n in range(0, 101, 2):
        sum += n
    return sum

def map_sum_two(a, b):
    return f"a + b = {a + b}"

if __name__ == "__main__":
    # with ThreadPoolExecutor(3) as pool:
    #     ag1 = [5,6,8]
    #     ag2 = [10,5,32]
    #     res = pool.map(map_sum_two, ag1, ag2) # 一键提交任务
    #     print(res)
    #     for r in res:
    #         print(r)

    # with ThreadPoolExecutor(3) as pool:
    #     res1 = pool.submit(sum_js) # 逐个提交任务
    #     res2 = pool.submit(sum_os)
    #     val1 = res1.result() # 获取结果
    #     val2 = res2.result()
    #     print(f"{res1=}, {res2=}")
    #     print(f"{val1=}, {val2=}")

    # with ThreadPoolExecutor(3) as pool:
    #     pool.submit(print, "线程1")
    #     pool.submit(print, "线程2")

    print("主线程结束")