from typing import Dict, Any

import pandas as pd




def run(
    inputs: Dict[str, pd.DataFrame],
    parameters: Dict[str, Any],
    configs: Dict[str, Any]
) -> Dict[str, pd.DataFrame]:

    df = inputs["Forecast_Scenarios"]
    return{"Published":df}

if __name__ == "__main__":
    

    input_tables_names = []
    inputs = {}
    for table in input_tables_names:
        
        inputs[table] = pd.read_csv(f"../data/inputs/{table}.csv")
        

    parameters = {
        "test_parameter": "test_value",
    }

    outputs = run(
        inputs=inputs,
        parameters=parameters,
        
        configs={}
        
    )

    for k, v in outputs.items():
        
        v.to_csv(f"../data/outputs/{k}.csv", index=False)
        
