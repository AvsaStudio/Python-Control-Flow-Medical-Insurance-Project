# Add your code here
def analyze_smoker(smoker_status):
  if smoker_status == 1:
    print("To lower your cost, you should consider quitting smoking.")
  else:
    print("Smoking is not an issue for you.")

# Function to estimate insurance cost:
def estimate_insurance_cost(name, age, sex, num_of_children, smoker):
    estimated_cost = 400*age - 128*sex + 425*num_of_children + 10000*smoker - 2500
    print(name + "'s Estimated Insurance Cost: " + str(estimated_cost) + " dollars.")
    analyze_smoker(smoker)
    return estimated_cost


# Estimate Sally's insurance cost

sally_insurance_cost = estimate_insurance_cost(
    name='Sally', 
    age=34, 
    sex=0, 
    num_of_children=2, 
    smoker=0
)
