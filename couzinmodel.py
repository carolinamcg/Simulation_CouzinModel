import mesa
import numpy as np
import math

from agent import CouzinAgent
from space import Arena

#agent's BL defined as 1 unit (radius un draw_agent in serevr.py)

class CouzinModel(mesa.Model):
    def __init__(
        self,
        population_size: int,
        dt: float=0.1, #seconds,  response latency of fish
        attraction_radius: float=8.0,
        orientation_radius: float=5.0,
        repulsion_radius: float=2.0,
        perception_field: float=360.0, 
        turning_rate: float=10, #degrees per second
        speed: float=1, #unites per second
        error: float=0.2, #rad, SD of a spherically wrapped Gaussian distribution
        effective_radius: float=None, #radius of the arena
        starting_radius: float=5.0
    ):
        self.population_size = population_size
        self.dt = dt
        assert attraction_radius > orientation_radius,\
            "Attraction radius should be >= orientation radius "
        self.attraction_radius = attraction_radius
        assert orientation_radius > repulsion_radius,\
            "Orientation radius should be > repulsion radius "
        self.orientation_radius = orientation_radius
        self.repulsion_radius = repulsion_radius
        self.perception_field = perception_field
        self.turning_rate = turning_rate
        self.max_theta = (turning_rate*math.pi/180) * dt
        self.speed = speed
        self.error = error
        self.starting_radius = starting_radius

        self.running = True

        if effective_radius is None:
            effective_radius = np.sqrt(population_size)
        assert effective_radius > self.starting_radius,\
            "Effective radius too small for starting radius"
        self.effective_radius = effective_radius

        self.space = Arena(
            x_max=self.effective_radius,
            y_max=self.effective_radius,
            x_min=-self.effective_radius,
            y_min=-self.effective_radius,
            torus=False) 

        self.schedule = mesa.time.RandomActivation(self)
        self.make_agents()
        self.datacollector = mesa.DataCollector(
            model_reporters={},
            agent_reporters={"position": lambda a: a.get_position(), "velocity": lambda a: a.get_velocity()}
        )

    def get_behavior_radius(self):
        return self.repulsion_radius, self.orientation_radius, self.attraction_radius

    def make_agents(self):
        """
        Create self.population_size-many agents with uniform-random starting
        positions.
        """
        #INITIALIZE W/ AT LEAST ONE NEIGHBOUR FISH
        for i in range(self.population_size):
            pos_r = np.random.uniform(low=0., high=self.starting_radius)
            pos_theta = np.random.uniform(low=0., high=2*np.pi)
            pos_x = pos_r * np.cos(pos_theta)
            pos_y = pos_r * np.sin(pos_theta)
            
            vel_r = 1.  #np.random.uniform(low=0., high=1.)
            vel_theta = np.random.uniform(low=0., high=2*np.pi)
            vel_x = vel_r * np.cos(vel_theta)
            vel_y = vel_r * np.sin(vel_theta)
            state = np.array([pos_x, pos_y, vel_x, vel_y])

            agent = CouzinAgent(i, self, state)
            pos = agent.get_position()
            self.schedule.add(agent)
            self.space.place_agent(agent, pos)

    def step(self):
        self.datacollector.collect(self)
        self.schedule.step()

if __name__ == "__main__":
    N=3
    model = CouzinModel(
        population_size=N,
        dt=0.1, #seconds,  response latency of fish
        attraction_radius=4, #8,
        orientation_radius=3, #5,
        repulsion_radius=0.1, #2,
        perception_field=360,
        turning_rate=10, #degrees per second
        speed=1, #units per second
        error=0.2, #rad, SD of a spherically wrapped Gaussian distribution
        effective_radius=5, #9, #radius of the arena
        starting_radius=4.0
    )
    for i in range(100):
        model.step()

    agent_data = model.datacollector.get_agent_vars_dataframe()
    agent_data.head()