from setuptools import setup, find_packages

setup(
    name="snapshot",
    version="0.1.0",
    description="System snapshot utility",
    author="Faizan Khan",
    packages=find_packages(),
    entry_points={
        "console_scripts": [
            "snapshot=snapshot.snapshot:main"
        ]
    },
    install_requires=["psutil"],
)
