import os

def load_company_docs(company):
    path = f"data/company_docs/{company.lower()}"
    docs = []

    if not os.path.exists(path):
        return docs

    for file in os.listdir(path):
        with open(os.path.join(path, file), "r", encoding="utf-8") as f:
            docs.append(f.read())

    return docs
