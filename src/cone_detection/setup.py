from setuptools import setup
package_name = 'cone_detection'

setup(
    name=package_name,
    version='0.0.1',
    packages=[package_name],
    install_requires=['setuptools', 'ultralytics', 'opencv-python', 'numpy'],
    zip_safe=True,
    maintainer='Falcone Racing',
    maintainer_email='you@example.com',
    description='YOLOv8 cone detector node for ROS 2 Jazzy',
    license='MIT',
    entry_points={'console_scripts': [
        'detect_node = cone_detection.detect_node:main',
    ]},
)
