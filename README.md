# 🚀 DashGen AI Studio 4.0

An automated and interactive dashboard builder designed to simplify data analysis, visualization, and dashboard creation.

## 🌐 Live Demo

[Launch DashGen AI Studio](https://dashgen-ai-studio.onrender.com)

## 📌 Project Overview

DashGen AI Studio enables users to transform raw datasets into meaningful and interactive dashboards without requiring extensive coding knowledge.

It provides automatic dashboard generation, manual visualization, data transformation, and portable project saving.

## ✨ Key Features

- Automatic dashboard generation
- Manual dashboard creation
- CSV and Excel data import
- Interactive charts and KPI cards
- Data cleaning and transformation
- Missing value and duplicate detection
- Dynamic filtering and slicers
- Custom themes and color palettes
- Drag, resize, and customize visuals
- Multiple dashboard pages
- Save and reopen projects
- HTML, PNG, PDF and CSV export
- Presentation mode
- Web API data import
- MySQL and SQL Server import for trusted local use

## 🛠️ Technologies Used

- Python
- Flask
- HTML5
- CSS3
- JavaScript
- Gunicorn
- GitHub
- Render Cloud Hosting

## 📂 Project Structure

```text
DashGen-AI-Studio/
├── templates/
│   └── index.html
├── app.py
├── requirements.txt
├── sample_sales.csv
├── .gitignore
└── README.md
```

## ⚙️ Installation and Setup

Clone the repository:

```bash
git clone https://github.com/skirfan2006/DashGen-AI-Studio.git
cd DashGen-AI-Studio
```

Install dependencies on Windows:

```bash
py -3.11 -m pip install -r requirements.txt
```

Run the application:

```bash
py -3.11 app.py
```

Open in your browser:

http://127.0.0.1:5000

## 📊 How to Use

1. Open the application.
2. Upload a CSV or Excel dataset.
3. Select Auto Generate or Manual mode.
4. Create and customize visualizations.
5. Apply filters and data transformations.
6. Save or export your dashboard.

## 🎯 Applications

- Business Intelligence
- Sales Analysis
- Financial Reporting
- Educational Data Analysis
- Customer Analytics
- Data Visualization
- Business Performance Monitoring

## ☁️ Deployment

The application is hosted on Render using Gunicorn.

## 🔒 Limitations and Security

- Supports up to 50,000 rows.
- Excel import uses the first sheet.
- Charts require an internet connection.
- Calculations support basic arithmetic operations.
- HTML exports are static snapshots.
- Project files contain dataset information.
- No authentication or external AI API integration.
- Do not configure private database credentials on the public deployment.
- Database import is intended for trusted local environments.
- Render free hosting may take time to start after inactivity.

## 👨‍💻 Developer

**Shaik Irfan**

GitHub: https://github.com/skirfan2006

## ⭐ Support

If you find this project useful, consider giving this repository a star.

---

Built with Python and a passion for Data Analytics and Dashboard Development.
