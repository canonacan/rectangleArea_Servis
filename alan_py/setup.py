
from setuptools import find_packages, setup

package_name = 'alan_py'

setup(
    name=package_name,
    version='0.0.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages',
            ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='muhammed',
    maintainer_email='canonacan26@gmail.com',
    description='Rectangle area ROS 2 service client and server',
    license='Apache-2.0',
    entry_points={
        'console_scripts': [
            'server = alan_py.server:main',
            'client = alan_py.client:main',
        ],
    },
)
