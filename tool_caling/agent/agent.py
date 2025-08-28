class Agent:
    def __init__(self, name, instructions, model):
        self.name = name
        self.instructions = instructions
        self.model = model
        self.tools = []

    def add_tool(self, tool):
        self.tools.append(tool)

    def get_all_tools(self, *args, **kwargs):
        return self.tools
    # Add more methods as needed for your agent's logic
