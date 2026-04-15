from config import get_generator_llm

def insight_agent(state):
    llm = get_generator_llm()

    prompt = f"""
    You are a business analyst.
    Based on this data analysis:
    {state['analysis']}
    Generate meanigful insignt.
    """
    response = llm.invoke(prompt)

    return {
        'insight':response.content
    }