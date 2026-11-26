from setuptools import setup, find_packages, Extension
import sys

extensions = [
    Extension(
        'resimkit._accel',
        ['resimkit/_accel.c'],
        extra_compile_args=['-O3'] if sys.platform != 'win32' else [],
    )
]

setup(
    name='resimkit',
    version='5.4.0',
    description='High-performance image rendering library with LANCZOS resampling',
    author='Atilla Mammadli',
    packages=find_packages(),
    ext_modules=extensions,
    install_requires=['Pillow>=9.0', 'piexif>=1.1.0'],
    python_requires='>=3.8',
    entry_points={
        'console_scripts': [
            'render-image=resimkit.__main__:main',
        ],
    },
)
