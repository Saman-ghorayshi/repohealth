from setuptools import setup, find_packages

setup(
    name="repohealth",
    version="0.1.0",
    packages=find_packages(),
    description="check github repo hygiene",
    python_requires=">=3.10",
    entry_points={"console_scripts": ["repohealth=repohealth.cli:main"]},
)
