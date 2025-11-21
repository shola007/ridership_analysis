# **Financial Transactions Summary Tool**

Team: FinTech Summar-Eyes  
Sprint Duration: 1 Week

## 

## **Project Overview**

This project is a modular Python tool designed to analyze financial transaction data. It was built during a one-week simulated Agile sprint to demonstrate collaborative software development practices using GitHub and Taiga.  
The tool reads a raw dataset (financial\_transactions.csv), cleans the data, and generates key business insights and financial summaries.

## 

## **Features & Reports**

The tool generates the following 5 functional reports:

1. **Total Sales by Payment Type:** A summary of total revenue collected via Credit, Debit, and Transfer.  
2. **Payment Method Size Analysis:** Compares the average transaction size across different payment methods.  
3. **Monthly Sales Trend:** Analysis of total sales volume over time (includes a reusable Matplotlib plot object).  
4. **Top 10 VIP Customers:** Identifies top customers based on total spending history.  
5. **Customer Summary:** Interactive lookup for specific customer spending habits.
##

All functions are reusable and test-driven, following the user stories defined for the sprint.
##  

## **Project Structure**

financial\_project/  
├── data/  
│   └── financial\_transactions.csv  \# The source dataset  
├── output/                         \# Generated CSVs and PNGs  
├── src/  
│   ├── \_\_init\_\_.py  
│   ├── functions.py                \# Reusable logic (returns objects)  
│   └── main.py                     \# Main execution script  
├── tests/                           \# Unit tests <br>
│   ├── test\_us\_1.py              <br>
│   ├── test\_us\_2.py              <br>
│   ├── test\_us\_3.py              <br>
│   ├── test\_us\_4.py              <br>
│   ├── test\_us\_5.py              <br>
│   ├── test\_us\_6.py              <br>
│   └── test\_us\_7.py  
├── .gitignore  
└── README.md

## **Setup & Installation**

1. **Clone the repository:**  
   git clone \[https://github.com/Your-Username/Your-Repo-Name.git\](https://github.com/Your-Username/Your-Repo-Name.git)  
   cd Your-Repo-Name

2. **Install dependencies:**  
   pip install pandas matplotlib seaborn

## **How to Run**

To generate the full summary report and artifacts:  
python src/main.py

## **How to Test**

We use pytest (or manual scripts) for automated testing.  
python tests/test\_us\_4.py

*Developed for Assignment 2: Financial Transactions Summary Tool*

*University of Niagara Falls*

*Msc. Data Analytics*
