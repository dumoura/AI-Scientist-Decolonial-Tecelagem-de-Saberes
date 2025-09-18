"""
Setup script para o AI Scientist Decolonial
"""

from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

with open("requirements.txt", "r", encoding="utf-8") as fh:
    requirements = [line.strip() for line in fh if line.strip() and not line.startswith("#")]

setup(
    name="ai-scientist-decolonial",
    version="1.0.0",
    author="Professor dumoura",
    author_email="dumoura@universidade.edu",
    description="Sistema de descoberta científica automatizada com perspectiva decolonial",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/dumoura/ai-scientist-decolonial",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Education",
        "Intended Audience :: Science/Research",
        "License :: OSI Approved :: Creative Commons License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Topic :: Scientific/Engineering :: Artificial Intelligence",
        "Topic :: Education",
        "Topic :: Sociology",
    ],
    python_requires=">=3.8",
    install_requires=requirements,
    entry_points={
        "console_scripts": [
            "ai-scientist-decolonial=main:main",
        ],
    },
    keywords="ai, decolonial, machine learning, indigenous knowledge, epistemology",
    project_urls={
        "Bug Reports": "https://github.com/dumoura/ai-scientist-decolonial/issues",
        "Source": "https://github.com/dumoura/ai-scientist-decolonial",
        "Documentation": "https://github.com/dumoura/ai-scientist-decolonial/blob/main/README.md",
    },
)
