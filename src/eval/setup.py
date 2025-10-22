from setuptools import setup
package_name = 'eval'

setup(
    name=package_name,
    version='0.0.1',
    packages=[package_name],
    install_requires=['setuptools', 'numpy', 'matplotlib', 'pandas'],
    zip_safe=True,
    maintainer='Falcone Racing',
    maintainer_email='you@example.com',
    description='Evaluation scripts for perception and navigation metrics',
    license='MIT',
    entry_points={'console_scripts': []},
)
