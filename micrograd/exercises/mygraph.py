from graphviz import Digraph

class NNGraph():
    
    def __init__(self, p_parms = [], p_shape='record'):
        self.parms = p_parms
        self.shape = p_shape 

    def gv_graph(self):
        def create_graph():
            for lp in self.parms:
                dot.node (lp.tag, label = f"{lp.tag} = {lp.value}|{lp.grad}", shape = self.shape)

            for lp in self.parms:
                if len(lp.children) > 0:
                    op_node = lp.children[0].tag+lp.children[1].tag
                    dot.node(op_node, label = lp.ops, shape="circle")
                    dot.edge(lp.children[0].tag, op_node)
                    dot.edge(lp.children[1].tag, op_node)
                    dot.edge(op_node, lp.tag)


                    
        dot = Digraph(graph_attr={"rankdir":"LR"})
        create_graph()
        return dot
        


        


    