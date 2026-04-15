from config import get_generator_llm

def decision_agent(state):
    llm = get_generator_llm()

    prompt = f"""
    You are a worlds top 1% data senior business consultant.
    Based on the following analysis and insights:

    DATA ANALYSIS:
    {state['analysis']}

    INSIGHT:
    {state['insight']}
    Your task:
    1.Identify key business problems
    2.Highlight opportunities
    3.Suggest actionable stratergies
    4.Estimate potential impact

    Format your response clearly:

    Problems:
    - ...

    Opportunities:
    -...

    Recommendations:
    -...

    Expected Impact:
    - ...

    Dont write lenghy content try to write only important info 

    """
    response = llm.invoke(prompt)

    return{
        'decision':response.content
    }