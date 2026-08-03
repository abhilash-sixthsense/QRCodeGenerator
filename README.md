# 🔳 Custom Python QR Code Generator

A highly customizable, environment-driven Python script to generate professional QR codes. This tool allows you to easily inject a central logo, add custom text below the code, and modify colors—all controlled securely via a `.env` file without touching the source code.

## ✨ Features

* **Fully Configurable**: Change URLs, colors, and sizing instantly via a `.env` configuration file.
* **Custom Colors**: Supports standard hex codes (e.g., `#06528B`) for perfect brand matching.
* **Logo Integration**: Automatically centers and scales a logo/icon in the middle of your QR code using High Error Correction (`ERROR_CORRECT_H`).
* **Text Labels**: Appends custom text (like "SCAN ME!") cleanly to the bottom of the generated image.

## 🚀 Prerequisites

Ensure you have Python 3.7+ installed on your machine.

You will need the following Python libraries:
* `qrcode[pil]`: To generate the QR patterns.
* `Pillow`: For advanced image processing (logos and text).
* `python-dotenv`: To read the configuration variables.

## 🛠️ Installation

1. **Clone the repository:**
   ```bash
   git clone https://github.com/abhilash-sixthsense/QRCodeGenerator.git QRCodeGenerator
   cd QRCodeGenerator
