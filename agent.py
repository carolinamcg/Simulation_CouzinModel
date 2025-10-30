import mesa
import numpy as np
import math

from enum import Enum
from utils import solve_quadratic_equations

def normalise(x):
    return x / np.linalg.norm(x)

class CouzinAgent(mesa.Agent):
    """ """

    def __init__(self, unique_id: int, model: mesa.Model, state: np.ndarray):
        super().__init__(unique_id, model)
        self.state = state
        self.all_agents = self.model.schedule.agents

    def get_position(self):
        return self.state[:2]

    def get_velocity(self):
        return self.state[2:]

    def update_state(self, pos, v):
        self.state[:2] = pos
        self.state[2:] = v
    
    def norm(self, v):
        return np.linalg.norm(v)
        #return np.sqrt(np.sum(v**2))

    def orientation(self, no):
        do = [0, 0]  # xy direction
        for neighbor in no:
            vj = neighbor.get_velocity()
            #do += (vj)/self.norm(vj)
            do += vj
        do /= self.norm(do)
        return do
    
    def repulsion_atraction(self, c):
        sum = 0
        for cjf in c:
            rjf = cjf / self.norm(cjf)
            sum += rjf
        d = sum / self.norm(sum) #unit vector
        return d

    def get_direction_vector(self):
        rr, ro, ra = self.model.get_behavior_radius()
        pf = self.get_position() 
        nr, nr_c, no, na, na_c = self.model.space.get_couzin_neighbors(
            unique_id=self.unique_id, pos=pf, radius=[rr, ro, ra], include_center=False
        ) 

        df = np.array([0,0])
        if len(nr) > 0:
            df = - self.repulsion_atraction(nr_c)
        else: # if no neighbours are within the zone of repulsion
            if len(no) > 0 and len(na)>0:
                do = self.orientation(no)
                da = self.repulsion_atraction(na_c)
                df = 1/2 * (do + da)
                df = df / self.norm(df) #unit vector in the direction of df
            elif len(na) > 0: #neighbors just in the atraction zone
                df = self.repulsion_atraction(na_c)
            elif len(no) > 0:
                df = self.orientation(no)
        
        if np.all(df==np.array([0,0])): # if the social forces result in a zero vector, or if no individuals are detected
            df = self.get_velocity() 
        
        assert np.isclose(self.norm(df),1), "New direction vector df should be an unit vector"
        
        return df

    def angle_between_vectors(self, x, y):
        """Angle between vectors, between 0 and pi radians, no sign"""
        u, v = normalise(x), normalise(y)
        return np.arccos(np.clip(np.dot(u, v), -1.0, +1.0))

    def signed_angle_between_vectors(self, x, y):
        """A different algorithms to calculate angle between vectors,
        between -pi and pi radians
        """
        angle = np.arctan2(y[..., 1], y[..., 0]) - np.arctan2(x[..., 1], x[..., 0])
        #angle = signed angle from x towards y (theta_y - theta_x)
        # |angle| <= pi
        # if angle==+pi or -pi: y and x are antiparallel -> this returns -pi
        # otherwise: (angle + np.pi) < (2 * np.pi) and so the % operation will return the former,
        # which gives: (angle + np.pi) - np.pi = angle
        return (angle + np.pi) % (2 * np.pi) - np.pi

    def get_new_v(self, d, v):
        theta = self.signed_angle_between_vectors(v,d)
        if np.absolute(theta) < self.model.max_theta: #angle between unit direction vectors v and d < max allowed theta
            return d
        else: #we want to rotate v by max_theta towards d
            rot_angle = self.model.max_theta * (theta/np.absolute(theta))

            c, s = np.cos(rot_angle), np.sin(rot_angle)
            R = np.array(((c, -s), (s, c))) #rotation matrix to rotate v by theta
            new_v = np.matmul(R, v)
            assert np.isclose(self.norm(new_v),1), "New vf should be an unit vector"
            return new_v

    '''
    def get_new_v(self, d, v):
        if np.arccos(np.clip( np.dot(v,d), -1.0, 1.0)) < self.model.max_theta: #angle between unit direction vectors v and d < max allowed theta
            return d
        else: #we want to rotate v by max_theta towards d
            rot_d = np.array([-d[1], d[0]]) #rotate d 90 degrees counter-clockwise
            if np.dot(v, rot_d) > 0: #d is on the right side of v
                theta = -self.model.max_theta
            elif np.dot(v, rot_d) < 0: #d is on the left side of v
                theta = self.model.max_theta
            else: #v and d are antiparallel, so left or right is indifferent
                theta = np.random.choice([-self.model.max_theta, -self.model.max_theta])

            c, s = np.cos(theta), np.sin(theta)
            R = np.array(((c, -s), (s, c))) #rotation matrix to rotate v by theta
            new_v = np.matmul(R, v)
            assert np.isclose(self.norm(new_v),1), "New vf should be an unit vector"
            return new_v
    '''

    #TODO: check the link to see if everything was understood and correct; check if this is == o Heras paper
    def reflection_at_borders(self, pos: np.ndarray, v: np.ndarray):
        """
        https://math.stackexchange.com/questions/13261/how-to-get-a-reflection-vector

        Compute the reverse of the component of the velocity prependicular to the border, when fish touch the arena border.
        Returns the new reverted velocity vector as a reflection of the current velocity of the agent.

        pos = current agent's position, which is also a point of the arena's borders
        v = current agent's velocity/direction unit vector
        """
        n = -pos #normal vector to the surface at point (x,y)
            #we approximate teh surface at the point in question to its tangent line
        n /= self.norm(n) #normalize n to unit vector

        #v=incident vector (also a unit vector here)
        #the dot product is the projection of v on n
        r = v - 2*(np.dot(v,n))*n #reflected velocity vector
        r /= self.norm(r)
        return r

    def get_lambda(self, p, new_p):
        # c = l*new_p + (1-l)*p (intersection point)
        #c[0]**2 + c[1]**2 = r**2
        #solve w.r.t l

        a = np.sum(new_p**2) + np.sum(p**2) - 2*np.dot(p,new_p)
        b = -2*np.sum((p**2)) + 2*np.dot(p,new_p)
        c = np.sum(p**2)  - self.model.effective_radius**2

        if (b*b-4*a*c) < 0:
            print(p, new_p)

        l1, l2 = solve_quadratic_equations(a,b,c)
        
        if l1 >=0 and l1 <=1:
            l = l1
        elif l2 >=0 and l2<=1:
            l = l2
        else:
            print("WTF: ", l1, l2)
        #assert l1==l2, "It should be only one solution to lambda = fraction of trajectory length that surpasses the border"

        return l
    
    def border_intersection(self, pos, new_pos, new_vf):
        l = self.get_lambda(pos, new_pos)
        c = l*new_pos + (1-l)*pos
        new_vf = self.reflection_at_borders(c, new_vf)
        new_pos = c + self.model.speed * self.model.dt * l * new_vf #speed*dt*lambda = step size remaining from c
        assert not self.model.space.out_of_borders(new_pos), "Error: border intersection should give a new position inside the borders"
        return new_pos, new_vf
        
    
    def verify_pos(self, pos, new_pos, new_vf):
        if not self.model.space.out_of_borders(new_pos):
            return new_pos, new_vf
        else:
            new_pos, new_vf = self.border_intersection(pos, new_pos, new_vf)
            return new_pos, new_vf
            #print("Current pos: ", pos)
            #rint("Wanted pos OUT Of BOUNDS: ", new_pos)

    def get_new_position(self):
        pos = self.get_position()
        v = self.get_velocity()
        
        if self.model.space.reach_borders(pos): #never happens
            new_vf = self.reflection_at_borders(pos, v)
            new_pos = pos + self.model.speed * self.model.dt * new_vf
            assert not self.model.space.reach_borders(new_pos), "Error in new position: Agent was already on the arena border in the previous step"
            return new_pos, new_vf

        else:
            df = self.get_direction_vector()
            new_vf = self.get_new_v(df, v)
            new_pos = pos + self.model.speed * self.model.dt * new_vf

            new_pos, new_vf = self.verify_pos(pos, new_pos, new_vf)

            return new_pos, new_vf

    #TODO: BLIND SPACE
    def step(self):
        new_pos, new_vf = self.get_new_position()

        self.model.space.move_agent(self, new_pos)
        self.update_state(new_pos, new_vf) #for now, df is the new unit vector v(t+dt)
