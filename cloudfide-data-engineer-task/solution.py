import pandas as pd
import re

def add_virtual_column(df: pd.DataFrame, role: str, new_column: str) -> pd.DataFrame:
    """
    Creates a new DataFrame with an additional virtual column calculated based on the specified role.
    Includes strict validation of column names and allowed operations.
    """
    empty_df = pd.DataFrame([])

    # 1. Validation: Column labels must consist only of letters and underscores
    valid_name_pattern = re.compile(r'^[a-zA-Z_]+$')
    
    if not valid_name_pattern.match(new_column):
        return empty_df
        
    for col in df.columns:
        if not isinstance(col, str) or not valid_name_pattern.match(col):
            return empty_df

    # 2. Validation: The role must contain only allowed characters
    # Allowed: letters, underscores, spaces, and operators +, -, *
    valid_role_pattern = re.compile(r'^[a-zA-Z_ \+\-\*]+$')
    if not valid_role_pattern.match(role):
        return empty_df

    # 3. Validation: Extract column names used in 'role' and check if they exist in df
    # We find all words consisting of letters and underscores
    cols_in_role = re.findall(r'[a-zA-Z_]+', role)
    
    for col in cols_in_role:
        if col not in df.columns:
            return empty_df

    # 4. Calculation
    try:
        # Create a copy to avoid modifying the original DataFrame (best practice)
        df_result = df.copy()
        
        # Use pandas built-in eval function to safely calculate the mathematical expression
        df_result[new_column] = df_result.eval(role)
        
        return df_result
    except Exception:
        # In case of any evaluation error (e.g. malformed mathematical expression)
        return empty_df