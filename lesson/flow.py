from langgraph.graph import StateGraph, START, END
from typing import TypedDict


# ============================================
# STEP 1: Define the State (Memory Structure)
# ============================================

class BMIState(TypedDict):
    weight_kg: float
    height_m: float
    bmi_value: float
    bmi_label: str


# ============================================
# STEP 2: Create BMI Agent Class
# ============================================

class BMIAgent:
    """
    A simple BMI calculator using LangGraph.
    
    Flow:
    START → calculate_bmi → label_bmi → END
    """

    def __init__(self):
        # Build and compile the graph when object is created
        self.graph = self._build_graph()

    # --------------------------------------------
    # Internal Method: Build Workflow
    # --------------------------------------------
    def _build_graph(self):
        workflow = StateGraph(BMIState)

        # Add nodes
        workflow.add_node("calculate_bmi", self._calculate_bmi)
        workflow.add_node("label_bmi", self._label_bmi)

        # Define flow
        workflow.add_edge(START, "calculate_bmi")
        workflow.add_edge("calculate_bmi", "label_bmi")
        workflow.add_edge("label_bmi", END)

        return workflow.compile()

    # --------------------------------------------
    # Node 1: Calculate BMI
    # --------------------------------------------
    def _calculate_bmi(self, state: BMIState) -> BMIState:
        weight = state["weight_kg"]
        height = state["height_m"]

        bmi = weight / (height ** 2)

        state["bmi_value"] = round(bmi, 2)
        return state

    # --------------------------------------------
    # Node 2: Label BMI
    # --------------------------------------------
    def _label_bmi(self, state: BMIState) -> BMIState:
        bmi = state["bmi_value"]

        if bmi < 18.5:
            state["bmi_label"] = "Underweight"
        elif 18.5 <= bmi <= 24.9:
            state["bmi_label"] = "Normal weight"
        elif 25 <= bmi <= 29.9:
            state["bmi_label"] = "Overweight"
        else:
            state["bmi_label"] = "Obese"

        return state

    # --------------------------------------------
    # Public Method to Run the Agent
    # --------------------------------------------
    def run(self, weight_kg: float, height_m: float):
        initial_state = {
            "weight_kg": weight_kg,
            "height_m": height_m
        }

        return self.graph.invoke(initial_state) # type: ignore


# ============================================
# STEP 3: Use the Agent
# ============================================

if __name__ == "__main__":
    agent = BMIAgent()

    result = agent.run(weight_kg=75, height_m=1.78)

    print(result)
