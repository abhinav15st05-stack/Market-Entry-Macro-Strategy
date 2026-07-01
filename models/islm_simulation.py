# IS-LM Framework Simulation for Market Entry Analysis

def calculate_is_curve(autonomous_consumption, marginal_propensity, investment_base, interest_sensitivity, gov_spending, taxes, interest_rate):
    """Calculates GDP (Y) from the Goods Market Equilibrium (IS Curve)"""
    # Y = [C_0 + c(Y-T) + I_0 - b*r + G]
    multiplier = 1 / (1 - marginal_propensity)
    autonomous_spending = autonomous_consumption - (marginal_propensity * taxes) + investment_base + gov_spending
    y = multiplier * (autonomous_spending - (interest_sensitivity * interest_rate))
    return y

def calculate_lm_curve(money_supply, price_level, money_demand_y, money_demand_r, output):
    """Calculates Interest Rate (r) from the Money Market Equilibrium (LM Curve)"""
    # M/P = k*Y - h*r  =>  r = (k*Y - M/P) / h
    real_money_supply = money_supply / price_level
    interest_rate = ((money_demand_y * output) - real_money_supply) / money_demand_r
    return interest_rate

if __name__ == "__main__":
    print("--- Macroeconomic Simulation: Target Market (Vietnam) ---")
    
    # IS Parameters
    C0 = 200      # Autonomous Consumption
    MPC = 0.75    # Marginal Propensity to Consume
    I0 = 300      # Base Investment
    b = 50        # Sensitivity of investment to interest rate
    G = 250       # Government Spending (Subsidies/Infrastructure)
    T = 100       # Taxes
    
    # LM Parameters
    M = 500       # Nominal Money Supply
    P = 2.0       # Price Level (Inflation index)
    k = 0.5       # Sensitivity of money demand to income
    h = 25        # Sensitivity of money demand to interest rate
    
    # Simulating finding the equilibrium
    # Assuming a simplified equilibrium Y and solving for r to demonstrate logic
    assumed_Y = 2200
    equilibrium_r = calculate_lm_curve(M, P, k, h, assumed_Y)
    calculated_Y = calculate_is_curve(C0, MPC, I0, b, G, T, equilibrium_r)
    
    print(f"Projected Equilibrium Interest Rate (Corporate Borrowing Cost): {equilibrium_r:.2f}%")
    print(f"Projected Equilibrium National Income (Market Size Y): ${calculated_Y:,.2f} Billion")
    print("\nStrategic Insight: An expansionary fiscal policy (increasing G) by the host government will shift the IS curve right, increasing total market size but potentially crowding out private investment due to higher interest rates.")