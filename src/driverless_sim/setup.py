from setuptools import setup

package_name = 'driverless_sim'

setup(
    name=package_name,
    version='0.0.1',
    packages=[package_name],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Falcone Racing',
    maintainer_email='you@example.com',
    description='Gazebo + ROS 2 launch environment for driverless vehicle simulation',
    license='MIT',
    entry_points={
        'console_scripts': [],
    },
)
