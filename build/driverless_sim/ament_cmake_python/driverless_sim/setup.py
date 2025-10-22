from setuptools import find_packages
from setuptools import setup

setup(
    name='driverless_sim',
    version='0.0.1',
    packages=find_packages(
        include=('driverless_sim', 'driverless_sim.*')),
)
