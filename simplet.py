import json

data =  {
    "company_name": "OpenAI",
    "city": "San Francisco",
    "founded_year": 2015,
    "focus": "General-purpose LLMs",
    "employees_k": 1.7,
    "valuation_billion_usd": 80,
    "flagship_model": "GPT-4 / GPT-4o",
    "verdict": "Market Leader"
  }

def load_data():
    with open('LLM_details3.json', 'w') as file:
        data1 = json.dump(data, file, indent=4)

    
    with open('LLM_details3.json', 'r') as file:
        data2 = json.load(file)
        print(data2)


load_data()
