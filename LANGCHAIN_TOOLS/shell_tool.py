from langchain_community.tools import ShellTool


# Shell tool is used to "Run shell commands on this machine."
search_tool=ShellTool()

result=search_tool.invoke("ls")
print(result)
print(search_tool.name)
print(search_tool.description)
print(search_tool.args)

# Why do we use ShellTool?

# Normally, an LLM can only generate text. It cannot:

# Create folders
# Read local files
# Run Python scripts
# Execute Git commands
# Install packages

# ShellTool gives the agent the ability to perform these tasks by running terminal commands.