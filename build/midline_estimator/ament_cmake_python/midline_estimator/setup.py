from setuptools import find_packages
from setuptools import setup

setup(
    name='midline_estimator',
    version='0.0.1',
    packages=find_packages(
        include=('midline_estimator', 'midline_estimator.*')),
)
