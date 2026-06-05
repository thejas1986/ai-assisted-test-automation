# 🤖 AI-Assisted Test Automation

## Overview

AI-Assisted Test Automation is a Python-based project that explores how Large Language Models (LLMs) can support automation engineers during script development. As automation engineers, we often spend time translating test scenarios into automation code before actual testing can begin. This project generates Selenium Python scripts from natural language test scenarios, helping reduce repetitive coding effort and accelerate automation development.

---

## Problem

Building automation scripts manually is a necessary but often repetitive activity. Before execution, reporting, or framework integration can happen, engineers must first convert business requirements and test scenarios into code. This process can take considerable time, especially when dealing with large numbers of test cases or frequently changing requirements.

---

## Objective

I built this project to explore whether AI can assist automation engineers during the script creation process. The goal is not to replace automation engineers but to accelerate the initial development phase by generating Selenium Python scripts from simple test scenarios. Engineers can then review, refine, and adapt the generated scripts based on project-specific needs.

---

## Features

* Generate Selenium Python Automation Scripts
* Convert Natural Language Test Scenarios into Code
* Prompt Engineering-Based Code Generation
* Save Generated Scripts to File
* Input Validation
* Error Handling
* Environment Variable Management

---

## Architecture

```text
+----------------------------------+
| User Input                       |
| Test Scenario                    |
+----------------+-----------------+
                 |
                 v
+----------------------------------+
| Prompt Engineering Layer         |
+----------------+-----------------+
                 |
                 v
+----------------------------------+
| OpenAI GPT-4o Mini               |
+----------------+-----------------+
                 |
                 v
+----------------------------------+
| Response Processing              |
+----------------+-----------------+
                 |
                 v
+----------------------------------+
| Script Validation                |
+----------------+-----------------+
                 |
                 v
+----------------------------------+
| Selenium Python Script           |
+----------------------------------+
```

---

## Execution Flow

```text
+----------------------+
| Start Application    |
+----------+-----------+
           |
           v
+----------------------+
| Enter Test Scenario  |
+----------+-----------+
           |
           v
+----------------------+
| Generate Prompt      |
+----------+-----------+
           |
           v
+----------------------+
| Call OpenAI API      |
+----------+-----------+
           |
           v
+----------------------+
| Validate Response    |
+----------+-----------+
           |
           v
+----------------------+
| Save Script File     |
+----------+-----------+
           |
           v
+----------------------+
| Display Script       |
+----------------------+
```

---

## Example Input

```text
Verify user can login with valid credentials
```

---

## Example Output

```python
from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()

driver.get("https://example.com/login")

driver.find_element(
    By.ID,
    "username"
).send_keys("testuser")

driver.find_element(
    By.ID,
    "password"
).send_keys("password123")

driver.find_element(
    By.ID,
    "login"
).click()

assert "Dashboard" in driver.title

driver.quit()
```

---

## Technology Stack

| Component                | Technology         |
| ------------------------ | ------------------ |
| Programming Language     | Python             |
| AI Model                 | OpenAI GPT-4o Mini |
| Automation Framework     | Selenium           |
| Configuration Management | python-dotenv      |
| Output Format            | Python Script      |

---

## Repository Structure

```text
ai-assisted-test-automation/
│
├── examples/
│   ├── login-input.txt
│   └── login-output.py
│
├── .env.example
├── .gitignore
├── LICENSE
├── main.py
├── README.md
└── requirements.txt
```

---

## Setup

### Clone the Repository

```bash
git clone <repository-url>
cd ai-assisted-test-automation
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Configure Environment Variables

Create a `.env` file in the project root:

```text
OPENAI_API_KEY=your_api_key_here
```

### Run the Application

```bash
python main.py
```

---

## Future Enhancements

* Generate Page Object Model (POM) Classes
* Generate Pytest-Based Automation Scripts
* Generate Data-Driven Automation Scripts
* Generate API Automation Scripts
* Generate Playwright Automation Scripts
* Generate Framework Components
* Integration with Test Management Tools

---

## Key Learnings

* Learned how carefully designed prompts can influence the quality and structure of AI-generated automation scripts.
* Explored practical applications of LLMs in automation engineering workflows.
* Gained experience generating executable Selenium Python scripts using AI.
* Improved understanding of how AI can assist repetitive automation development activities.
* Demonstrated how AI can accelerate script creation while keeping human review, validation, and engineering judgment as part of the automation process.

---

## License

This project is licensed under the MIT License.
