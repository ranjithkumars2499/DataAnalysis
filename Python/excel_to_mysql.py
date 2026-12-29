
import pandas as pd
from sqlalchemy import create_engine

# 1. Excel File Path
file_path = "../Dataset/Sales_Performance_Dataset.xlsx"

# 2. MySQL Connection
engine = create_engine(
    "mysql+pymysql://root:root@localhost:3306/sales_company"
)

# 3. Read all Excel Sheets
sheets = pd.read_excel(file_path, sheet_name=None)

# 4. Import each Sheet into MySQL
for sheet_name, df in sheets.items():

    table_name = sheet_name.lower()

    df.to_sql(
        name=table_name,
        con=engine,
        if_exists="replace",
        index=False
    )

    print(table_name, "imported successfully")

# 5. Final Message
print("All data imported successfully!")
print("Done")
