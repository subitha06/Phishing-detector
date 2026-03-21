# Phishing Detection System (Machine Learning + Flask + Chrome Extension)

A complete cybersecurity project that detects whether a URL or file is safe or phishing using Machine Learning, a Flask-based web application, and a Chrome browser extension.

---

## Features

* User Authentication (Login and Register)
* URL Phishing Detection
* File Security Analysis
* Password Strength Checker
* Risk Score (0–100%)
* Threat Level Indicator (Low / Medium / High)
* AI-style Security Reports
* Downloadable Reports (DOCX format)
* Chrome Extension for real-time phishing detection

---

## Machine Learning

* Algorithm: Random Forest Classifier
* Feature Extraction includes:

  * URL length
  * Number of dots (.)
  * Presence of special characters (@, -, //)
  * HTTPS usage
  * Suspicious URL patterns

---

## Project Structure

```plaintext
phishing_detector/
│
├── app.py
├── model.pkl
├── feature_extraction.py
├── users.db
│
├── templates/
│   ├── login.html
│   ├── url_page.html
│   ├── file_page.html
│   └── password_page.html
│
└── chrome_extension/
    ├── manifest.json
    ├── background.js
    ├── popup.html
    ├── popup.js
```

---

## Requirements

Install the required dependencies:

```bash
pip install flask scikit-learn python-docx
```

---

## How to Run the Project

### 1. Start the Backend Server

```bash
python app.py
```

Open the application in your browser:

```
http://127.0.0.1:5000
```

---

### 2. Using the Web Application

#### Login / Register

* Create a new account or log in with existing credentials.

#### URL Scan

* Enter a URL and click Scan.
* The system will display:

  * Result (Safe or Phishing)
  * Risk Score
  * Threat Level
  * Detailed Report

#### File Scan

* Upload a file (text-based formats supported).
* The system analyzes content for suspicious patterns.

#### Password Check

* Evaluate password strength and receive security suggestions.

#### Reports

* "See Report" displays a detailed explanation.
* "Download Report" generates a concise report in DOCX format.

---

## Chrome Extension Setup

### Step 1

Open Chrome and navigate to:

```
chrome://extensions/
```

### Step 2

Enable Developer Mode.

### Step 3

Click "Load Unpacked".

### Step 4

Select the `chrome_extension` folder from the project directory.

---

## Extension Functionality

* Automatically scans the currently opened website.
* Sends the URL to the Flask backend for analysis.
* Displays a warning popup if the website is detected as phishing.

---

## Important Notes

* The Flask backend must be running for the extension to function.
* The extension works only on HTTP/HTTPS websites.
* Chrome internal pages (chrome://) are not supported.

---

## Troubleshooting

### Extension not working

* Ensure the Flask server is running.
* Reload the extension from Chrome Extensions page.
* Check browser console for errors.

### No popup alert

* Verify the `/predict` API is working correctly.
* Confirm that the background script is loaded.

### Files not visible in extension folder

* Ensure all files are saved properly.
* Use "Reveal in File Explorer" to verify location.

---

## Future Enhancements

* Automatic blocking of phishing websites
* Scan history tracking per user
* Enhanced UI and animations
* Real-time alerts with sound notifications
* Deployment to cloud for public access

---

## Author

Developed as a cybersecurity and machine learning project integrating:

* Machine Learning Model
* Web Application
* Browser Extension

---

## Conclusion

This project demonstrates a practical phishing detection system combining machine learning, web technologies, and browser-level security to enhance safe browsing practices.
