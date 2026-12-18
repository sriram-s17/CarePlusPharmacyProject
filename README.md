# CarePlus: Pharmacy Sales, Billing & Customer Review Analytics
 
A team data project that turns a neighbourhood pharmacy's messy billing records and customer reviews into decisions the owner can act on.
 
The owner's notebook showed revenue of **Rs 85,345**. After cleaning the data, the correct figure is **Rs 83,825**, confirmed independently in Python, SQL and Pandas.
 
> This project uses a practice dataset created for a training program. It is not real customer data.
 
## The problem
 
The pharmacy owner had a year of billing records he could not trust. Some bills were written twice, quantities were wrong, customer ages were missing and payment methods were spelled in many different ways. He also did not know what customers were unhappy about.
 
## What we did
 
The workflow follows one rule: **detect in SQL, fix in Pandas, verify in SQL.**
 
1. **Clean the data.** Found and fixed 4 problems in 406 billing records: duplicate bills, wrong quantities, missing ages and inconsistent payment labels.
2. **Build a database.** Created a SQLite database with constraints, then used JOIN and GROUP BY queries to answer the owner's questions.
3. **Explore and visualize.** Made 4 charts: sales by category, sales by month, bills by weekday and payment mix.
4. **Predict and group.** Trained 4 machine learning models and compared each against a simple baseline.
5. **Analyze reviews with GenAI.** Grouped 30 customer reviews by complaint and drafted customer replies. Every number the AI gave was checked against Pandas.
6. **Report.** Wrote a one-page memo for the owner with 3 recommendations.
 
## Key results
 
| Question | Result |
|---|---|
| Correct revenue | Rs 83,825 (raw notebook total: Rs 85,345) |
| Best-selling category | Vitamins, 43% of revenue |
| Busiest period | Weekends carry 33% of bills |
| Payment mix | 71% of payments are digital |
| Top complaints | Stock shortages and long billing queues, then home delivery and pricing |
| Payment-type model | Random forest reached 78% accuracy against a 67% baseline |
| Customer segments | K-Means grouped customers into 3 buying types |
 
## Models used
 
| Model | Purpose |
|---|---|
| Linear Regression | Predict the bill amount |
| Decision Tree | Predict digital payment vs cash |
| Random Forest | Predict payment type (stronger than the single tree) |
| K-Means | Group customers by buying behaviour |
 
## Tech stack
 
Python, SQLite, Pandas, Matplotlib, scikit-learn, Generative AI (via the Groq API)
 
## Project structure
 
```
careplus_project.py        Main script (run this)
data/
  medicines.csv            Medicine catalogue
  customers.csv            Customer details (phone numbers are masked)
  bills.csv                Billing records
  reviews.csv              Customer reviews
clean/                     Cleaned data (created on run)
charts/                    The 4 charts (created on run)
output/
  owner_memo.txt           One-page memo for the owner (created on run)
careplus_raw.db            SQLite database of the raw data (created on run)
careplus.db                SQLite database of the cleaned data (created on run)
```
 
## How to run
 
1. Install Python 3 and the packages:
 
   ```bash
   pip install pandas matplotlib scikit-learn openai
   ```
 
2. Put the `data/` folder next to `careplus_project.py`.
 
3. Optional, for the GenAI review analysis: set your Groq API key.
 
   ```bash
   # macOS / Linux
   export GROQ_API_KEY="your-key-here"
 
   # Windows (PowerShell)
   $env:GROQ_API_KEY="your-key-here"
   ```
 
   No key? Set `USE_API = False` in the script. It will print each prompt so you can paste it into any chatbot instead.
 
4. Run the script from the project folder:
 
   ```bash
   python careplus_project.py
   ```
 
The script deletes and rebuilds the `.db` files each time, so every run starts fresh.
 
## Data privacy
 
Phone numbers and personal details in customer reviews are masked before anything is sent to the AI model.
 
## Team
 
Built by a team of 7 members during the Data Analytics and AI Foundation Program at Sri Sri Rural Talent Innovation Centre (SSRTIC), Papanasam, Dec 2026.

My role: Team Lead
- Led the team and assigned tasks.
- Helped teammates who got stuck.
- Explained the project goals and walked everyone through the code.
 
## Author
 
**Sriram Selvamani**
[LinkedIn](https://www.linkedin.com/in/sriram-selvamani/) | [GitHub](https://github.com/sriram-s17) | [Portfolio](https://sriram-selvamani.vercel.app/)
 
