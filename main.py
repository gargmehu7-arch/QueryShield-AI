from db_utils import get_db_schema, execute_safe_sql
from llm_engine import generate_sql

def run_queryshield():
    schema = get_db_schema()
    print("=== QueryShield AI Initialized ===")
    print("Type 'exit' to quit.\n")

    while True:
        question = input("Ask a business question: ")
        if question.lower() == 'exit':
            break
            
        try:
            sql_query = generate_sql(question, schema)
            print(f"\n[Generated SQL]: {sql_query}")
            
            result_df = execute_safe_sql(sql_query)
            print("\n[Result]:")
            print(result_df.to_string(index=False))
            print("-" * 50)
            
        except PermissionError as pe:
            print(f"\n[BLOCKED]: {pe}\n")
        except Exception as e:
            print(f"\n[ERROR]: {e}\n")

if __name__ == "__main__":
    run_queryshield()
