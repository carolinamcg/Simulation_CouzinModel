import mesa

from couzinmodel import CouzinModel
from agent import CouzinAgent
from SimpleContinuousModule import SimpleCanvas


def agent_draw(agent: CouzinAgent):
    return {
        "Shape": "circle",
        "r": 1, #=BL
        "Filled": "true"
        #"Color": "Red" if agent.discrete_state == DiscreteState.NONSOCIAL else "Blue"
        }

agent_canvas = SimpleCanvas(agent_draw, 500, 500) #visualisation elements
model_params = {
    "population_size":100,
    "dt":0.1, #seconds,  response latency of fish
    "attraction_radius":4, #5,
    "orientation_radius":3, #4,
    "repulsion_radius":0.1,
    "perception_field":360,
    "turning_rate":10, #degrees per second
    "speed":1, #unites per second
    "error":0.2, #rad, SD of a spherically wrapped Gaussian distribution
    "effective_radius":5, #9, #radius of the arena
    "starting_radius":4.0
}

server = mesa.visualization.ModularServer(
    CouzinModel, [agent_canvas], "Couzin Model", model_params
)
