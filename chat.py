from rag import answer, load_index

index = load_index()
print("Ask your document (type exit to stop)")
while True:
    q = input("\nQuestion: ").strip()
    if q.lower() == "exit":
        break
    if q:
        text, sources, seconds = answer(q, *index)
        print("\nAnswer:", text)
        print("Pages used:", [p for p, _ in sources], f"| {seconds:.1f} s")