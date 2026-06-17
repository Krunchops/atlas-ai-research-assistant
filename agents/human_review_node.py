def human_review_node(state):
    print("\n INSIDE HUMAN REVIEW NODE")
    reflection=state["reflection"]
    insight=state["insights"]
    print("\n")
    print("="*50)
    print("ATLAS REFLECTION")
    print("="*50)
    print(reflection)
    print("\n")
    print("ATLAS INSIGHT")
    print(insight)
    choice=input("continue(y/n)")
    instruction=""
    count=state["human_revision_count"]
    if choice.lower()=="y":
        count=count+1
        instruction=input("What should Atlas investigate next?\n")
    return {
        "human_decision":{
            "continue_research":
                choice.lower()=="y",
            "user_instruction": 
                instruction,
            "human_revision_count":count
        }
    }