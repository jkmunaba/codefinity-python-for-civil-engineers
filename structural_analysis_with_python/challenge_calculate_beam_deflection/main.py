def max_beam_deflection(w, L, E, I):
    # Write your code here
    pass
    deflection = (5*w*L**4) / (384*E*I)
    return deflection

# Sample input values
w = 10.0         # kN/m
L = 6.0          # m
E = 200e6        # kN/m^2 (200 GPa)
I = 8e-4         # m^4

result = max_beam_deflection(w, L, E, I)
print(result)
