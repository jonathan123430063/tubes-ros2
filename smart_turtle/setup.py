from setuptools import find_packages, setup

package_name = 'smart_turtle'

setup(
    name=package_name,
    version='0.1.0',
    packages=find_packages(exclude=['test']),
    data_files=[
        ('share/ament_index/resource_index/packages', ['resource/' + package_name]),
        ('share/' + package_name, ['package.xml']),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Kelompok Tubes Robotika Medis',
    maintainer_email='jonathan.123430063@student.itera.ac.id',
    description='Kontrol kura-kura turtlesim lewat keyboard memakai dua node ROS 2.',
    license='MIT',
    entry_points={
        'console_scripts': [
            'keyboard_publisher = smart_turtle.keyboard_publisher:main',
            'turtle_controller = smart_turtle.turtle_controller:main',
        ],
    },
)
