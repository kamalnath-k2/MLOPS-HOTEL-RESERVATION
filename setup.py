from setuptools import setup, find_packages

with open("requirement.txt") as f:
    requirements = f.read().splitlines()

setup(
    name = "Hotel_reservation",
    version = "0.1",
    author = "Kamal", 
    packages=find_packages(),  
    install_requires = requirements,
    zip_safe=False,
)