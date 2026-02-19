from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="text-utils-sample",
    version="0.1.0",
    author="Анастасия Голубцова",
    author_email="asya_asya_18_02@mail.ru",
    description="Утилиты для работы с текстом: анализ, форматирование, проверки",
    long_description=long_description,
    long_description_content_type="text/markdown",
    packages=find_packages(),
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
    python_requires='>=3.6',
    install_requires=[],  
)
