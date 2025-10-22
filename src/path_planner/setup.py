from setuptools import setup
package_name = 'path_planner'

setup(
    name=package_name,
    version='0.0.1',
    packages=[package_name],
    install_requires=['setuptools', 'numpy'],
    zip_safe=True,
    maintainer='Falcone Racing',
    maintainer_email='you@example.com',
    description='Pure Pursuit controller for ROS 2 Jazzy driverless simulation',
    license='MIT',
    entry_points={'console_scripts': [
        'pure_pursuit_node = path_planner.pure_pursuit_node:main',
    ]},
)
