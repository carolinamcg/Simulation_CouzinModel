#https://github.com/projectmesa/mesa/blob/main/mesa/space.py

import mesa
import numpy as np

class Arena(mesa.space.ContinuousSpace):

    def __init__(self,
        x_max: float,
        y_max: float,
        torus: bool,
        x_min: float = 0,
        y_min: float = 0,
    ):

        super().__init__(x_max, y_max, torus, x_min, y_min)

    def get_couzin_neighbors(
        self, unique_id: int, pos: np.ndarray, radius: np.ndarray, include_center: bool = True
    ):
        """Get all agents within a certain radius.
        Args:
            pos: (x,y) coordinate tuple to center the search at.
            radius: Get all the objects within these distances of the center: (repulsion, orientation, atraction radius)
            include_center: If True, include an object at the *exact* provided
                            coordinates. i.e. if you are searching for the
                            neighbors of a given agent, True will include that
                            agent in the results.
        """
        if self._agent_points is None:
            self._build_agent_cache()

        c_vectors = self._agent_points - np.array(pos)
        deltas = np.abs(c_vectors)
        if self.torus:
            deltas = np.minimum(deltas, self.size - deltas)
        dists = deltas[:, 0] ** 2 + deltas[:, 1] ** 2

        #inside atraction radius
        (idxs,) = np.where(dists <= radius[2]**2)
        #neighbors = None
        #if len(idxs) != 0:
        nr, nr_c, no, na, na_c = [], [], [], [], []
        for agent_i in idxs:
            if include_center or agent_i != unique_id: # dists[agent_i] > 0:
                if dists[agent_i] < radius[0]**2: #repulsion zone
                    nr.append(self._index_to_agent[agent_i])
                    nr_c.append(c_vectors[agent_i]) #vector of distance between agent_i and focal

                elif dists[agent_i] >= radius[0]**2 and dists[agent_i] < radius[1]**2: #orientation zone
                    no.append(self._index_to_agent[agent_i])

                elif dists[agent_i] >= radius[1]**2 and dists[agent_i] <= radius[2]**2: #attraction zone
                    na.append(self._index_to_agent[agent_i])
                    na_c.append(c_vectors[agent_i])
        
        #neighbors = [nr, np.array(nr_r), no, na, np.array(na_r)]
        
        return nr, np.array(nr_c), no, na, np.array(na_c)

    def reach_borders(self, pos: np.ndarray) -> bool:
        #SHOULD IT BE (self.model.effective_radius - BL/2)**2 ?????????????????????
        assert -self.x_min == self.x_max == -self.y_min == self.y_max, "Arena is not circular"
        norm_squared = pos[0]**2 + pos[1]**2
        radius_squared = self.x_max**2
        return np.isclose(norm_squared, radius_squared) or norm_squared > radius_squared
    
    def out_of_borders(self, pos: np.ndarray) -> bool:
        #SHOULD IT BE (self.model.effective_radius - BL/2)**2 ?????????????????????
        assert -self.x_min == self.x_max == -self.y_min == self.y_max, "Arena is not circular"
        return (pos[0]**2 + pos[1]**2) > self.x_max**2

    '''
    def out_of_bounds(self, pos: FloatCoordinate) -> bool:
        """Check if a point is out of bounds. SQUARED ARENA"""
        x, y = pos
        return x < self.x_min or x >= self.x_max or y < self.y_min or y >= self.y_max
    '''