# 📊 Syntecxhub CSV → Excel Converter

A Python-based automation tool that reads CSV files, cleans and normalizes data, handles missing values, parses date columns, and exports the processed data into an Excel (.xlsx) file.

This project was developed as part of the Syntecxhub Python Programming Internship Program.

---

## 🚀 Features

- Convert CSV files to Excel (.xlsx)
- Remove duplicate records
- Handle missing values automatically
- Parse date columns
- Normalize column names
- Command-Line Interface (CLI) support
- Logging for tracking execution
- Error handling for invalid files
- Generate clean Excel reports

---

## 🛠️ Technologies Used

- Python 3
- Pandas
- OpenPyXL
- Argparse
- Logging

---

## 📂 Project Structure

```text
Syntecxhub_CSV_Excel_Converter/
│
├── converter.py
├── sample.csv
├── requirements.txt
├── README.md
│
└── logs/
    └── converter.log
```

---

## 📦 Installation

### Clone Repository

```bash
git clone https://github.com/yourusername/Syntecxhub_CSV_Excel_Converter.git

cd Syntecxhub_CSV_Excel_Converter
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Usage

### Command

```bash
python converter.py -i sample.csv -o output.xlsx
```

### Parameters

| Argument | Description |
|----------|-------------|
| -i | Input CSV file path |
| -o | Output Excel file path |

### Example

```bash
python converter.py -i employees.csv -o employees_report.xlsx
```

---

## 🔄 Data Cleaning Operations

### 1. Duplicate Removal

Removes repeated rows from the dataset.

### 2. Missing Value Handling

#### Text Columns

Missing values are replaced with:

```python
"Unknown"
```

#### Numeric Columns

Missing values are replaced with the column mean.

### 3. Column Name Standardization

Example:

```text
Joining Date
```

becomes

```text
joining_date
```

### 4. Date Parsing

Automatically detects and converts date columns into proper datetime format.

---

## 📊 Sample Input

```csv
Name,Age,Department,Joining Date,Salary
John,25,IT,2024-01-15,45000
Mary,,HR,2024-02-10,40000
Alex,30,,2024-03-05,
John,25,IT,2024-01-15,45000
```

---

## 📈 Sample Output

| name | age | department | joining_date | salary |
|------|-----|------------|--------------|--------|
| John | 25 | IT | 2024-01-15 | 45000 |
| Mary | 27.5 | HR | 2024-02-10 | 40000 |
| Alex | 30 | Unknown | 2024-03-05 | 42500 |

Duplicates are removed and missing values are handled automatically.

---

## 📝 Logging

Execution logs are stored in:

```text
logs/converter.log
```

Example:

```text
2026-06-22 10:15:30 INFO Reading file sample.csv
2026-06-22 10:15:31 INFO Cleaning data
2026-06-22 10:15:32 INFO Conversion completed successfully
```

---

## ⚠️ Error Handling

The application handles:

- Missing files
- Empty CSV files
- Invalid data formats
- Unexpected runtime errors

---

## 🎯 Learning Outcomes

Through this project, you will gain practical experience in:

- Data Cleaning
- Data Preprocessing
- File Handling
- Python Automation
- Excel Report Generation
- Error Handling
- Logging
- CLI Application Development

---

## 🔮 Future Enhancements

- Data Quality Reports
- Automated Charts
- Multiple CSV Support
- GUI Version using Tkinter
- Summary Statistics Sheet
- Data Validation Rules

---

## 👨‍💻 Author

**Nishanth Sake**

Artificial Intelligence & Machine Learning Student | Data Science Enthusiast | Python Developer

---

## 📜 License

This project is developed for educational and internship purposes under the Syntecxhub Internship Program.
