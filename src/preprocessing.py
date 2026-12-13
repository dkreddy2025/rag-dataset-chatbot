import pandas as pd
from typing import List, Dict


def prepare_documents(df: pd.DataFrame) -> List[Dict]:
    documents = []
    columns = df.columns.tolist()

    for idx, row in df.iterrows():
        parts = [f"{col}: {str(row[col]).strip()}" for col in columns if str(row[col]).strip()]
        combined_text = " | ".join(parts)

        documents.append({
            "doc_id": idx,
            "text": combined_text,
            "metadata": row.to_dict()
        })

    return documents