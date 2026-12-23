# Copyright (c) 2026 Kentaro Harata
# SPDX-License-Identifier: MIT

from setuptools import find_packages, setup

package_name = 'regen_power_monitor'

setup(
    name=package_name,
    version='0.0.1',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
         ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Kentaro Harata',
    maintainer_email='s21c1097xt@chibatech.ac.jp',
    description='A ROS 2 node for monitoring battery regenerative power.',
    license='MIT',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'regen_power_monitor = '
            'regen_power_monitor.regen_power_monitor_node:main',
        ],
    },
)
