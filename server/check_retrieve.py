from knowledge import retrieve

for src in ["problem-framing", "persona", "user-journey", "moscow"]:
    doc = retrieve("criteria", source=src, k=8)

    print(f"{src}: {len(doc)} documents")

    for d in doc:
        print(d.page_content)