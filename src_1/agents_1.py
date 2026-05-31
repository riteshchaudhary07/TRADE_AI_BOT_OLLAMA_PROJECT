from src_1.llm_1 import load_llm
from src_1.prompts_1 import finance_prompt

llm = load_llm()

def analyze_stock(data):

    final_prompt = finance_prompt.format(
        data=data.tail().to_string()
    )

    response = llm.invoke(final_prompt)

    return response