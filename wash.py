import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl
import matplotlib.pyplot as plt

# Define fuzzy variables
dirtiness = ctrl.Antecedent(np.arange(0, 11, 1), 'dirtiness')
fabric = ctrl.Antecedent(np.arange(0, 11, 1), 'fabric')
wash_time = ctrl.Consequent(np.arange(0, 61, 1), 'wash_time')
water_temp = ctrl.Consequent(np.arange(0, 101, 1), 'water_temp')
detergent = ctrl.Consequent(np.arange(0, 101, 1), 'detergent')

# Membership functions
dirtiness.automf(3)  # Auto 'low', 'medium', 'high'
fabric.automf(3)
wash_time.automf(3)
water_temp.automf(3)
detergent.automf(3)

# Define rules
rules = [ctrl.Rule(dirtiness['poor'] & fabric['poor'], (wash_time['poor'], water_temp['poor'], detergent['poor'])),
         ctrl.Rule(dirtiness['average'] & fabric['average'], (wash_time['average'], water_temp['average'], detergent['average'])),
         ctrl.Rule(dirtiness['good'] & fabric['good'], (wash_time['good'], water_temp['good'], detergent['good']))]

# Simulation setup
ctrl_sys = ctrl.ControlSystem(rules)
simulation = ctrl.ControlSystemSimulation(ctrl_sys)

# Run simulation
simulation.input['dirtiness'] = 7
simulation.input['fabric'] = 8
simulation.compute()
print("Wash Time:", simulation.output['wash_time'])
print("Water Temp:", simulation.output['water_temp'])
print("Detergent:", simulation.output['detergent'])

dirtiness.view()
fabric.view()
wash_time.view()
water_temp.view()
detergent.view()
plt.show()
