from setuptools import setup

# 打包第一个独立包
def package1():
    setup(
        name="atguigu_graphic", # 打包后的包名称，必须唯一
        version="0.1.0",        # 版本说明
        packages=["mygraphic"],  # 手动指定第一个包的目录
        python_requires=">=3.7", # python版本要求
    )

# 打包第二个独立包
def package2():
    setup(
        name="atguigu_math",
        version="0.1.0",
        packages=["mymath"],  # 手动指定第二个包的目录
        python_requires=">=3.7",
    )

if __name__ == "__main__":
    # 依次执行两个包的打包
    package1()
    # package2()