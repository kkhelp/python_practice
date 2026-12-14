"""
@Author: 匿名用户
@Date: 2026/12/12 16:26
@Desc: setup

打包
"""
from setuptools import setup, find_packages

setup(
    name="test_package1",  # 打包后的包名称，必须唯一
    version="0.1.0", # 版本号
    packages=find_packages(),  # 自动识别主包下的所有子包
    python_requires=">=3.7", # 指定python版本
)