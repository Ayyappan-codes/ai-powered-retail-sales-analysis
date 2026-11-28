# AI-POWERED RETAIL SALES ANALYSIS PROJECT
## README — Student Quick Start Guide

### 1. Project Overview

**Project Title:** AI-Powered Retail Sales Data Analysis and Business Intelligence System

This project analyzes retail sales data using Python, SQL, Power BI, and a local AI model.

The project includes:
- Data cleaning and Exploratory Data Analysis (EDA)
- SQL analysis using SQLite
- Interactive Power BI dashboard
- AI-generated business insights using Ollama

**Important:** Ollama runs locally on the computer. It must be installed and running for the AI integration to work.

### 2. Project Folder Structure

```text
AI_Powered_Retail_Sales_Analysis_Project/
│
├── Database/
│   └── retail_sales.db
│
├── Dataset/
│   └── Retail_Sales_Cleaned.csv
│
├── Documentation/
│
├── PowerBi/
│   └── AI_Integrated_Sales_and_Profit_Analysis.pbix
│
├── Presentation/
│
├── Project Report/
│
├── Python/
│   ├── AI_Retail_Sales_Analysis.ipynb
│   └── ollama_connection.py
│
└── README.txt
```

### 3. Recommended Execution Order

**Step 1 — Review the dataset**

Locate `Retail_Sales_Cleaned.csv` in the Dataset folder.

**Step 2 — Run the Google Colab notebook**

Open `AI_Retail_Sales_Analysis.ipynb` in Google Colab.

Run the notebook cells in order to review data cleaning, EDA, visualizations, and SQL analysis.

If the notebook requests a CSV upload, upload the provided dataset.

**Step 3 — Open the Power BI dashboard**

Open the `.pbix` file inside the PowerBi folder.

If Power BI reports a missing data source, update the source path to the location of `Retail_Sales_Cleaned.csv`.

Refresh the report and test the charts and slicers.

**Step 4 — Set up Ollama**

Install Ollama and download the model specified in the Installation Guide.

Ensure Ollama is running before executing the Python script.

**Step 5 — Run the Ollama connection script**

Open `ollama_connection.py` in the Python environment where the `requests` package is installed.

Update the CSV path in the script to the actual location of the cleaned dataset.

Run the script and review the AI-generated insights.

### 4. Python Environment Notes

The Python environment must have the required packages installed, including `pandas` and `requests`.

If `requests` is installed in Anaconda, use the Anaconda Python interpreter or launch IDLE from that environment.

Example, if Anaconda is installed at `D:\Anaconda`:

```cmd
D:\Anaconda\python.exe -m idlelib
```

Use the actual Anaconda Python path if it differs.

**Do not run a Streamlit chatbot for this project.** The student project uses the Ollama connection script only.

### 5. Important File Path Notes

- Local file paths differ from computer to computer.
- Update file paths wherever required.
- Keep the cleaned CSV in the Dataset folder.
- Do not rename CSV columns unless you also update the notebook, Power BI report, and Python script.
- If the Python script cannot find the CSV, verify the file path.
- The SQLite database is included for SQL analysis and demonstration.
- Keep a backup of the original project files before making changes.

### 6. Troubleshooting

**Problem: CSV file not found**

Solution: Update the CSV path in the notebook or Python script. In Power BI, update the data source path to the provided cleaned CSV.

**Problem: No module named requests**

Solution: Install the required packages in the Python environment used to run the script:

```cmd
python -m pip install requests pandas
```

If using Anaconda, run the command using the Anaconda Python executable.

**Problem: Ollama connection error**

Solution:
- Confirm Ollama is installed.
- Confirm the required model has been downloaded.
- Confirm Ollama is running locally.
- Check the local API endpoint configured in the Python script.

**Problem: Power BI Python visual does not run**

Solution:
- Open Power BI Options → Python scripting.
- Select the Python environment containing the required packages.
- Confirm Ollama is running if the visual calls the local model.

**Problem: Power BI reports a missing data source**

Solution: Open Data source settings and update the source path to the location of `Retail_Sales_Cleaned.csv`.

### 7. Student Submission Responsibilities

Students should prepare their own:
- Final project report
- Final presentation
- Screenshots showing the project running
- Student and institution details
- Explanation of the implementation, results, and conclusion

Students must understand the project workflow and be prepared to explain the Python, SQL, Power BI, and Ollama components during the project review.

Follow the mentor's separate submission instructions for file formats, naming conventions, and deadlines.

### 8. Project Workflow Summary

Retail CSV Dataset  
↓  
Google Colab — Python Data Cleaning, EDA, and SQL Analysis  
↓  
SQLite Database — `retail_sales.db`  
↓  
Cleaned CSV Dataset  
↓  
Power BI Dashboard — KPIs, Charts, and Slicers  
↓  
Python + Ollama — AI-Generated Business Insights

The AI integration uses a local model. It is not a custom model trained from scratch. Explain this accurately during the project presentation.

---

**End of README**
