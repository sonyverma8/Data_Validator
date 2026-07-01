from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as f:
    long_description = f.read()

setup(
    name="datavalidator",
    version="0.1.0",
    description="A lightweight Python library to validate datasets before EDA",
    long_description=long_description,
    long_description_content_type="text/markdown",
    author="Sony Verma",
    author_email="vermasony9161@gmail.com",
    url="https://github.com/sonyverma8/Data_Validator",
    packages=find_packages(exclude=["tests*"]),
    install_requires=[
        "pandas>=1.3.0",
        "numpy>=1.20.0",
    ],
    python_requires=">=3.7",
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Intended Audience :: Developers",
        "Topic :: Scientific/Engineering :: Information Analysis",
    ],
)
