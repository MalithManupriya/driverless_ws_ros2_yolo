from setuptools import setup
package_name = 'midline_estimator'

setup(
    name=package_name,
    version='0.0.1',
    packages=[package_name],
    install_requires=['setuptools', 'numpy'],
    zip_safe=True,
    maintainer='Falcone Racing',
    maintainer_email='you@example.com',
    description='Midline computation node for driverless simulation',
    license='MIT',
    entry_points={'console_scripts': [
        'midline_node = midline_estimator.midline_node:main',
    ]},
)
