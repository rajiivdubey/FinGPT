import pdfplumber

def read_pdf(file_path: str) -> list[dict]:
    #file_path =r"C:\Users\User\rajeev_dubey\FinGPT\uploaded_files\user_1\user_1_20260624_231733_rajeev_dubey_6_month_account_statement.pdf"
    with pdfplumber.open(file_path) as pdf:
        transactions = []
        for page in pdf.pages:
            tables = page.extract_tables()

            for table in tables:
                rows = table[1:]
                for row in rows:
                    transaction = {
                        "transaction_date": row[0],
                        "description": row[2],
                        "debit": row[3],
                        "credit": row[4],
                        "balance": row[5]
                    }

                    transactions.append(transaction)

        return transactions



