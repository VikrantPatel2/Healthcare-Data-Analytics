# Healthcare Data Analytics – Hospital Performance & Patient Management



\


## 👨‍💻 Author

**Vikrant Patel**

- **GitHub:** [VikrantPatel2](https://github.com/VikrantPatel2)
- **LinkedIn:** [Vikrant Patel](https://www.linkedin.com/in/vikrant-patel-8a5032286/)
- **Education:** B.Tech Biotechnology, NIT Jalandhar

---

## 1. Project Overview

The **Healthcare Data Analytics – Hospital Performance & Patient Management** project is an end-to-end data analytics solution designed to analyze synthetic healthcare data and generate meaningful insights into patient demographics, medical conditions, healthcare encounters, and financial transactions.

The project demonstrates how data analytics technologies can be integrated to transform raw healthcare datasets into structured information, analytical reports, and interactive dashboards.

Using Python for data preprocessing, PostgreSQL for database management, SQL for analytical querying, and Power BI for visualization, this project provides a comprehensive view of healthcare data.

**Dataset Disclaimer:** This project uses synthetic healthcare data generated through Synthea. It does not contain real patient information and is intended strictly for educational and portfolio purposes.

## 2. Project Objectives

- Analyze patient demographics, including gender and geographical distribution.
- Understand the distribution of recorded medical conditions.
- Evaluate patient encounter patterns and visit frequency.
- Analyze monthly healthcare encounter trends.
- Examine healthcare charges, payments, adjustments, and outstanding balances.
- Develop interactive dashboards to communicate analytical findings.
- Demonstrate an end-to-end data analytics workflow using industry-relevant tools.

## 3. Technology Stack

| Technology       | Purpose                                     |
| ---------------- | ------------------------------------------- |
| Python           | Data preprocessing and exploratory analysis |
| Pandas           | Data manipulation and cleaning              |
| NumPy            | Numerical operations                        |
| Matplotlib       | Data visualization                          |
| Seaborn          | Statistical visualization                   |
| PostgreSQL       | Relational database management              |
| SQL              | Data querying and analytical views          |
| Power BI         | Interactive dashboard development           |
| Jupyter Notebook | Data analysis and documentation             |

### Why These Technologies Were Used

- **Python:** Used to inspect, clean, transform, and analyze healthcare datasets.
- **Pandas and NumPy:** Used for missing-value analysis, duplicate handling, date conversions, and data transformations.
- **Matplotlib and Seaborn:** Used to visualize patient distributions, condition frequencies, and healthcare trends.
- **PostgreSQL:** Used to store structured healthcare datasets and organize information across relational tables.
- **SQL:** Used to create analytical queries, aggregate healthcare records, and build reusable database views.
- **Power BI:** Used to develop interactive dashboards with KPI cards, charts, filters, and slicers.

## 4. Dataset Description

**Dataset Source:** [Synthea – Synthetic Patient Data](https://synthetichealth.github.io/synthea/)

Synthea is a synthetic patient generator that produces realistic but artificial healthcare records.

The project uses datasets containing information such as:

| Dataset             | Description                                   |
| ------------------- | --------------------------------------------- |
| Patients            | Patient demographics and identification       |
| Encounters          | Healthcare visits and encounter details       |
| Conditions          | Recorded medical and other condition records  |
| Medications         | Medication-related information                |
| Procedures          | Healthcare procedures                         |
| Observations        | Clinical observations                         |
| Claims              | Healthcare claim information                  |
| Claims Transactions | Charges, payments, adjustments, and transfers |

The exact availability of datasets depends on the downloaded Synthea export.

**Data Privacy:** All records used in this project are synthetic and do not represent actual patients.

## 5. Project Workflow

### Phase 1 – Data Understanding

- Inspected available healthcare CSV files.
- Examined dataset dimensions, column names, and data types.
- Identified missing values and duplicate records.
- Evaluated the structure and relationships between datasets.

**Outcome:** Developed an understanding of the healthcare data and identified datasets required for analysis.

### Phase 2 – Data Cleaning and Preprocessing

- Standardized column names.
- Identified and handled exact duplicate records.
- Converted date columns into appropriate datetime formats.
- Examined missing values and maintained relevant clinical information.
- Prepared cleaned datasets for further analysis.

**Outcome:** Created structured datasets suitable for exploratory analysis and database loading.

### Phase 3 – Exploratory Data Analysis (EDA)

Performed exploratory analysis using Python, Pandas, Matplotlib, and Seaborn.

Key analysis areas:

- Patient gender distribution.
- Patient age distribution.
- Patient geographical distribution.
- Recorded condition frequencies.
- Healthcare encounter distribution.
- Monthly encounter trends.
- Patient visit frequency.
- Medication and procedure patterns.

**Outcome:** Identified patterns and distributions within the healthcare datasets and generated exploratory visualizations.

### Phase 4 – PostgreSQL Database Integration

- Created a PostgreSQL database named `healthcare_analytics`.
- Loaded cleaned healthcare datasets into PostgreSQL.
- Organized patient, encounter, condition, and claims information into separate tables.
- Used SQLAlchemy and Python for database integration.
- Verified imported tables and records.

**Outcome:** Established a centralized relational database for healthcare analytics.

### Phase 5 – SQL Analysis

Developed SQL queries and analytical views to extract meaningful information.

Key analytical areas:

- Total patient count.
- Total healthcare encounters.
- Recorded condition frequencies.
- Unique patients associated with conditions.
- Patient visit-frequency categories.
- Monthly encounter distribution.
- Encounter classification.
- Patient-level healthcare summaries.

**Analytical Views Developed:**

- `vw_patient_summary`
- `vw_disease_summary`
- `vw_monthly_encounters`
- `vw_patient_visit_frequency`
- `vw_hospital_kpi`

**Outcome:** Created reusable SQL views to support dashboard development and reporting.

### Phase 6 – Power BI Dashboard Development

Connected Power BI to PostgreSQL and developed a four-page interactive dashboard.

The dashboard presents patient demographics, recorded conditions, healthcare encounter activity, and financial transaction information.

### Phase 7 – Dashboard Validation and Formatting

- Reviewed KPI calculations.
- Checked relationships between patient, encounter, and condition tables.
- Validated chart configurations and aggregations.
- Reviewed slicers and filtering behavior.
- Applied consistent formatting across dashboard pages.

**Outcome:** Prepared the four-page Power BI dashboard for reporting and presentation.

## 6. Power BI Dashboard Pages

### Page 1 – Hospital Overview

**Purpose:** Provide a high-level overview of the healthcare dataset.

Key KPIs and visualizations:

- Total Patients.
- Total Encounters.
- Total Condition Records.
- Patients with Encounters.
- Patient Gender Distribution.
- Patient Distribution by City.
- Monthly Healthcare Encounter Trends.
- Encounters by Category.

**Business Value:** Helps users understand the overall patient population, geographical distribution, and healthcare encounter activity.

### Page 2 – Patient & Disease Analytics

**Purpose:** Understand patient characteristics and recorded condition patterns.

Key KPIs and visualizations:

- Total Patients.
- Patients with Conditions.
- Total Condition Records.
- Average Conditions per Patient.
- Top 10 Recorded Conditions.
- Gender-wise Condition Analysis.
- Patient Visit-Frequency Distribution.

**Business Value:** Helps identify frequently recorded conditions and understand how patient records are distributed across demographic groups.

### Page 3 – Encounter Analytics

**Purpose:** Analyze healthcare service utilization and encounter patterns.

Key KPIs and visualizations:

- Total Encounters.
- Unique Patients with Encounters.
- Average Encounters per Patient.
- Number of Encounter Categories.
- Encounters by Class.
- Monthly Encounter Trends.
- Encounter Distribution by Patient Gender.

**Business Value:** Provides insights into healthcare service utilization, encounter classifications, and patient visit activity.

### Page 4 – Financial Analytics

**Purpose:** Analyze healthcare financial transactions and payment activity.

Key KPIs and visualizations:

- Total Charges.
- Total Payments.
- Total Adjustments.
- Outstanding Amount.
- Total Claims.
- Transaction Type Distribution.
- Payment Method Distribution.
- Monthly Charges Trend.

**Business Value:** Helps understand financial transaction patterns, payment methods, and outstanding balances within the available synthetic claims data.

**Financial Note:** Charges, payments, adjustments, transfers, and outstanding amounts represent different transaction measures. They should not be combined indiscriminately.

## 7. Power BI Dashboard Screenshots

The following screenshots showcase the four interactive Power BI dashboard pages developed for this project.

## 7. Power BI Dashboard Screenshots

### Page 1 – Hospital Overview

<p align="center">
  <img src="./powerbi/screenshot/01_hospital_overview.png" width="100%" alt="Hospital Overview Dashboard">
</p>

### Page 2 – Patient & Disease Analytics

<p align="center">
  <img src="./powerbi/screenshot/02_patient_disease_analytics.png" width="100%" alt="Patient and Disease Analytics Dashboard">
</p>

### Page 3 – Encounter Analytics

<p align="center">
  <img src="./powerbi/screenshot/03_encounter_analytics.png" width="100%" alt="Encounter Analytics Dashboard">
</p>

### Page 4 – Financial Analytics

<p align="center">
  <img src="./powerbi/screenshot/04_financial_analytics.png" width="100%" alt="Financial Analytics Dashboard">
</p>
## 8. Key Analytical Findings

The following figures were confirmed during PostgreSQL analysis:

| Metric                         | Result |
| ------------------------------ | -----: |
| Total Patients                 |    112 |
| Total Encounters               |  7,548 |
| Total Condition Records        |  4,017 |
| Male Patients                  |     67 |
| Female Patients                |     45 |
| Average Encounters per Patient |  67.39 |
| Minimum Encounters per Patient |     10 |
| Maximum Encounters per Patient |    740 |

These figures describe the dataset used in this project and are not real-world hospital statistics.

## 9. Project Folder Structure

```text
Healthcare_Data_Analytics/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── notebooks/
│   ├── 01_data_understanding.ipynb
│   ├── 02_data_cleaning.ipynb
│   └── 03_exploratory_data_analysis.ipynb
│
├── sql/
│   └── healthcare_analysis.sql
│
├── src/
│   └── load_data_to_postgres.py
│
├── reports/
│   ├── charts/
│   ├── dataset_summary.csv
│   └── eda_summary.csv
│
├── powerbi/
│   ├── Healthcare_Analytics_Dashboard.pbix
│   └── screenshot/
│       ├── 01_hospital_overview.png
│       ├── 02_patient_disease_analytics.png
│       ├── 03_encounter_analytics.png
│       └── 04_financial_analytics.png
│
├── README.md
├── requirements.txt
└── .gitignore
```

## 10. Installation and Execution

### Step 1 – Clone the Repository

```bash
git clone https://github.com/VikrantPatel2/Healthcare-Data-Analytics.git
```

```bash
cd Healthcare-Data-Analytics
```

### Step 2 – Create a Virtual Environment

```bash
python -m venv venv
```

Activate it on Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### Step 3 – Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4 – Prepare the Dataset

- Download the synthetic healthcare CSV dataset from Synthea.
- Place the required CSV files inside `data/raw/`.
- Run the data understanding, cleaning, and EDA notebooks in sequence.

### Step 5 – Configure PostgreSQL

- Install PostgreSQL.
- Create a database named `healthcare_analytics`.
- Configure database credentials securely.
- Run the Python database-loading script.
- Execute the SQL analysis scripts.

### Step 6 – Open the Power BI Dashboard

- Open Power BI Desktop.
- Connect to the PostgreSQL database.
- Import the required tables and analytical views.
- Open the dashboard file from the `powerbi/` directory.
- Refresh the data if required.

## 11. Important Analytical Limitations

- The dataset is synthetic and should not be interpreted as actual hospital operational data.
- Recorded conditions may include social, administrative, and care-related records in addition to clinical diagnoses.
- Repeat encounters do not automatically indicate 30-day readmissions.
- Encounter duration should not automatically be interpreted as inpatient length of stay.
- The availability of financial information depends on the claims transaction records.
- The financial dashboard represents available synthetic transaction data rather than verified hospital revenue or profitability.

## 12. Future Enhancements

Potential improvements include:

- Developing predictive models for patient visit patterns.
- Identifying high-frequency healthcare utilization patterns.
- Building patient risk classification models.
- Developing healthcare cost prediction models.
- Automating data refresh and reporting.
- Deploying dashboards through Power BI Service.
- Building a healthcare analytics application using Streamlit.

## 13. Conclusion

This project demonstrates an end-to-end healthcare data analytics workflow, covering data understanding, preprocessing, exploratory analysis, PostgreSQL integration, SQL-based analysis, and interactive Power BI dashboard development.

By combining Python, SQL, PostgreSQL, and Power BI, the project transforms synthetic healthcare records into structured analytical insights and demonstrates practical skills in data analytics, database management, and business intelligence.

---

## Author

**Vikrant Patel**

- GitHub: [VikrantPatel2](https://github.com/VikrantPatel2)
- LinkedIn: [Vikrant Patel](https://www.linkedin.com/in/vikrant-patel-8a5032286/)

**Project:** Healthcare Data Analytics – Hospital Performance & Patient Management

**For educational and portfolio purposes only.**
