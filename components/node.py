
class Node:
    def __init__(self, layer):
        self.layer = layer
        self.input_value = 0
        self.output_value = 0
        self.connections = []
        
    def activate(self):
        def relu(value):
            if value <= 0:
                value = 0
            return value
        
        if self.layer == 1:
            self.output_value = relu(self.input_value)
            
        for connection in self.connections:
            weight = connection.weight
            next_node = connection.to_node
            
            next_node.input_value += self.output_value * weight
            
        