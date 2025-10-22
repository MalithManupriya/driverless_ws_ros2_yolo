from setuptools import find_packages
from setuptools import setup

setup(
    name='eval',
    version='0.0.1',
    packages=find_packages(
        include=('eval', 'eval.*')),
)
