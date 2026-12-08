
from rag.rag_pipeline import RAGPipeline


def main():

    pipeline = RAGPipeline(candidate_id="sujith")

    print("\n===== CareerMind AI =====")
    print("Ask questions about the candidate's resume.")
    print("Type 'exit' to quit.\n")

    while True:

        query = input("You: ").strip()

        if query.lower() == "exit":
            print("Goodbye!")
            break

        if not query:
            print("Please enter a question.")
            continue

        try:

            result = pipeline.ask(query)

            print("\nRetrieved Projects:")

            for project in result["retrieved_projects"]:
                print("-", project)

            response = result["response"]

            print("\nCareerMind AI:")
            print(response["answer"])

            print("\nSupporting Evidence:")

            for evidence in response["evidence"]:
                print("-", evidence["project_name"])
                print(" ", evidence["support"])

            print("\nMissing Evidence:")

            for item in response["missing_evidence"]:
                print("-", item)

            print("\nConfidence:", response["confidence"])
            print("\n" + "=" * 50 + "\n")

        except Exception as error:
            print("Error:", error)


if __name__ == "__main__":
    main()
