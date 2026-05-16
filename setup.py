#!/usr/bin/env python
"""
PADI AI Setup Configuration
Run with: python setup.py install
"""

from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="padi-ai",
    version="1.0.0",
    author="Your Name/Team",
    author_email="support@padiassistant.com",
    description="Nigerian AI Voice Assistant with payments, smart home, and advanced AI",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/yourusername/padi-ai",
    packages=find_packages(),
    classifiers=[
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "Intended Audience :: End Users/Desktop",
        "Topic :: Home Automation",
        "Topic :: Multimedia :: Sound/Audio :: Speech",
        "Natural Language :: English",
    ],
    python_requires=">=3.8",
    install_requires=[
        "SpeechRecognition>=3.10.0",
        "pyttsx3>=2.90",
        "spacy>=3.7.2",
        "langdetect>=1.0.9",
        "requests>=2.31.0",
        "anthropic>=0.7.1",
        "cryptography>=41.0.7",
        "python-dotenv>=1.0.0",
        "sqlalchemy>=2.0.23",
        "paho-mqtt>=1.6.1",
    ],
    extras_require={
        "dev": [
            "pytest>=7.4.3",
            "pytest-cov>=4.1.0",
            "black>=23.0",
            "flake8>=6.0",
        ],
        "google": [
            "google-cloud-speech>=2.21.0",
            "google-cloud-text-to-speech>=2.14.0",
        ],
        "payments": [
            "stripe>=7.4.0",
        ],
        "web": [
            "flask>=3.0.0",
            "fastapi>=0.104.1",
            "uvicorn>=0.24.0",
        ],
        "offline": [
            "vosk>=0.3.45",
            "pyaudio>=0.2.13",
        ],
    },
    entry_points={
        "console_scripts": [
            "padi=padi_core:main",
        ],
    },
    include_package_data=True,
    zip_safe=False,
)
