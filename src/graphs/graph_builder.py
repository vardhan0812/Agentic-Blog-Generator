from langgraph.graph import StateGraph,START,END
from src.llms.groq_llm import GroqLLM
from src.states.blogstate import BlogState
from src.nodes.blog_node import BlogNode

class GraphBuilder:
    def __init__(self,llm):
        self.llm=llm
        self.graph=StateGraph(BlogState)

    def build_topic_graph(self):
        """Build a graph to generate blogs based on topic
        """
        self.blog_node_obj = BlogNode(self.llm)

        #Nodes
        self.graph.add_node("title_creation",self.blog_node_obj.title_creation)
        self.graph.add_node("content_generator",self.blog_node_obj.content_generator)

        #edges
        self.graph.add_edge(START,"title_creation")
        self.graph.add_edge("title_creation","content_generator")
        self.graph.add_edge("content_generator",END)

        return self.graph
    
    def setup_graph(self, usecase):
        if usecase == "topic":
            self.build_topic_graph()
        
        return self.graph.compile()
    
## Below code is for langsmith langgraph studio
llm = GroqLLM().get_llm()
graph_builder = GraphBuilder(llm)
graph = graph_builder.build_topic_graph().compile()


    

