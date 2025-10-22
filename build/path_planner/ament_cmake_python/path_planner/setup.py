from setuptools import find_packages
from setuptools import setup

setup(
    name='path_planner',
    version='0.0.1',
    packages=find_packages(
        include=('path_planner', 'path_planner.*')),
)
