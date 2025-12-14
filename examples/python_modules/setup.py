"""
Setup script pentru client library Silkroad.
"""

from setuptools import setup, find_packages

setup(
    name="silkroad-client",
    version="0.1.0",
    description="Client library pentru API-ul Silkroad Server",
    author="Your Name",
    packages=find_packages(),
    install_requires=[
        "requests>=2.31.0",
    ],
    python_requires=">=3.8",
)
