from baseline.rule_based import rule_based_triage
from llm.azure_triage import llm_triage
from utils.io import save_results

OUTPUT_PATH = "data/results.json"

def main():
    print("\n🟢 Customer Feedback Triage System")
    print("Type 'exit' to stop\n")

    all_results = []

    while True:
        feedback = input("Enter customer feedback: ").strip()

        if feedback.lower() == "exit":
            break

        baseline_result = rule_based_triage(feedback)
        llm_result = llm_triage(feedback)

        result = {
            "feedback": feedback,
            "baseline_output": baseline_result,
            "llm_output": llm_result
        }

        all_results.append(result)

        print("\n--- TRIAGE RESULT ---")
        print(f"Category : {llm_result['category']}")
        print(f"Urgency  : {llm_result['urgency']}")
        print(f"Action   : {llm_result['action']}")
        print(f"Reason   : {llm_result['reasoning']}")
        print("---------------------\n")

    if all_results:
        save_results(OUTPUT_PATH, all_results)
        print(f"✅ Results saved to {OUTPUT_PATH}")

    print("👋 Exiting system")

if __name__ == "__main__":
    main()
