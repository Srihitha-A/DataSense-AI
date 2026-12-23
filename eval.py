import time                       
from core import load_csv, ask, run_select

CASES = [  
 ("Total sales?", 'SELECT SUM("Sales") FROM data'),
 ("Total profit?", 'SELECT SUM("Profit") FROM data'),
 ("How many unique orders?", 'SELECT COUNT(DISTINCT "Order ID") FROM data'),
 ("Total sales for each region", 'SELECT "Region", SUM("Sales") FROM data GROUP BY 1'),
 ("Which category has the highest profit? Return only its name", 'SELECT "Category" FROM data GROUP BY 1 ORDER BY SUM("Profit") DESC LIMIT 1'),
]

def norm(df):                      
    return sorted(str([round(v, 2) if isinstance(v, float) else v for v in row]) for row in df.values.tolist())

con = load_csv("superstore.csv")  
passed = 0                        
for q, gold in CASES:             
    try:
        ok = norm(ask(con, q)[1]) == norm(run_select(con, gold)) 
    except Exception as e:
        ok = False; print(e)
    passed += ok                  
    print("PASS" if ok else "FAIL", q)
    time.sleep(10)               
print(f"Accuracy: {passed}/{len(CASES)}")  
