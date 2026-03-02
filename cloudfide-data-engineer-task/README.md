# Support Data Engineer - Recruitment Task

This repository contains my solution for the **Virtual columns in pandas dataframe** recruitment task.

## 📌 Task Description
The objective is to implement the `add_virtual_column` function, which adds a new calculated column to a Pandas DataFrame based on a mathematical expression provided as a string.

### 🛡️ Validations Implemented
To ensure the function is robust and safe, the following strict validations were applied using Regular Expressions (`re`):
1. **Column Names Strict Rule:** All column labels (existing ones and the new one) must consist *only* of letters and underscores (`^[a-zA-Z_]+$`).
2. **Expression Safety:** The mathematical expression (`role`) can only contain variables, spaces, and the allowed basic operations (`+`, `-`, `*`). Any invalid characters (like `&`, `\`) result in returning an empty DataFrame.
3. **Column Existence Check:** Every variable referenced in the `role` is extracted and checked against existing `df.columns` before attempting calculation.

### 🚀 How to Run

1. **Clone the repository:**
   ```bash
   git clone <your-repository-url>
   cd <repository-name>