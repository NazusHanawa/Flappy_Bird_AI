import random

from components.node import Node
from components.connection import Connection

class Brain:
    def __init__(self, num_inputs):
        self.connections = []
        self.nodes = []
        self.num_inputs = num_inputs
        self.network = []
        self.layers = 2
        
        self._create_nodes()
        self._create_connections()
        
        self.generate_network()
        
    def think(self, vision):
        return self._feed_forward(vision)
    
    def generate_network(self):
        self._connect_nodes()
        self.network = []
        for i in range(self.layers):
            for node in self.nodes:
                if node.layer == i:
                    self.network.append(node)
    
    def clone(self, mutate_chance=0.8):
        clone_brain = Brain(self.num_inputs)
        
        for i, connection in enumerate(self.connections):
            weight = connection.weight
            if random.random() < mutate_chance:
                weight += random.uniform(-1, 1)
                weight = max(-1, min(1, weight))
            
            clone_brain.connections[i].weight = weight
            

        return clone_brain
    
    def _create_nodes(self):
        # Input nodes
        for i in range(self.num_inputs + 1):
            new_node = Node(0)
            self.nodes.append(new_node)
        
        # Output node
        new_node = Node(1)
        self.nodes.append(new_node)
    
    def _create_connections(self):
        for node in self.nodes:
            if node.layer == 0:
                new_connection = Connection(node, self.nodes[4], random.uniform(-1, 1))
                self.connections.append(new_connection)
                
    def _connect_nodes(self):
        for node in self.nodes:
            node.connections = []
            
        for connection in self.connections:
            from_node = connection.from_node
            from_node.connections.append(connection)
                    
    def _feed_forward(self, inputs):
        
        for i in range(self.num_inputs):
            self.nodes[i].output_value = inputs[i]
        
        self.nodes[self.num_inputs].output_value = 1 # Bias value
        
        for node in self.network:
            node.activate()
        
        output_value = self.network[-1].output_value
        
        self._reset()
        
        return output_value
    
    def _reset(self):
        for node in self.nodes:
            node.input_value = 0
            node.output_value = 0