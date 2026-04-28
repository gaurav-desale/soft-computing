import numpy as np
import matplotlib.pyplot as plt
import skfuzzy as fuzz
from skfuzzy import control as ctrl

traffic_flow = ctrl.Antecedent(np.arange(0, 101, 1), 'traffic_flow')
waiting_time = ctrl.Antecedent(np.arange(0, 61, 1), 'waiting_time')
light_duration = ctrl.Consequent(np.arange(0, 101, 1), 'light_duration')

traffic_flow.automf(3)      # poor, average, good
waiting_time.automf(3)      # poor, average, good
light_duration.automf(3)    # poor, average, good

rule1 = ctrl.Rule(
    traffic_flow['poor'] | waiting_time['poor'],
    light_duration['poor']
)

rule2 = ctrl.Rule(
    traffic_flow['average'] & waiting_time['average'],
    light_duration['average']
)

rule3 = ctrl.Rule(
    traffic_flow['good'] | waiting_time['good'],
    light_duration['good']
)

traffic_control = ctrl.ControlSystem([rule1, rule2, rule3])
simulation = ctrl.ControlSystemSimulation(traffic_control)

simulation.input['traffic_flow'] = 48
simulation.input['waiting_time'] = 15

simulation.compute()

print("Light Duration:", simulation.output['light_duration'])

light_duration.view(sim=simulation)
plt.show()