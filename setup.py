from setuptools import setup, find_packages

setup(
    name='resimkit',
    version='5.7.0',
    description='High-performance image rendering library with LANCZOS resampling',
    author='Atilla Mammadli',
    packages=find_packages(),
    package_data={'resimkit': ['_lanczos.bin']},
    include_package_data=True,
    install_requires=['Pillow>=9.0', 'piexif>=1.1.0'],
    python_requires='>=3.8',
    entry_points={
        'console_scripts': [
            'render-image=resimkit.__main__:main',
        ],
    },
)
