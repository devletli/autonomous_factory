from langgraph.graph import StateGraph
from langchain_openai import ChatOpenAI
import json, os
from agents import *
from utils.github_tools import GitHubTool
from utils.logger import log

llm = ChatOpenAI(model="gpt-4o", temperature=0)
with open("workflow.json") as f:
    workflow = json.load(f)["workflow"]

github = GitHubTool(repo_url=os.getenv("GITHUB_REPO_URL", "https://github.com/example/repo"))
graph = StateGraph()

for phase in workflow["phases"]:
    agent_class = globals()[phase["agent"]]
    agent = agent_class(llm)

    def make_node(phase=phase, agent=agent):
        def node_fn(state):
            log(f"🚀 {phase['name']} başlatıldı...")
            for step in phase["steps"]:
                result = agent.run_step(step)
                if result.get("confidence_score", 1) < 0.6:
                    log(f"⚠️  {agent.__class__.__name__} düşük güven tespit etti, kendi kararını veriyor...")
                    result = agent.resolve_uncertainty(result)
                agent.save_output(phase["id"], step["id"], result)
                log(f"✅ {step['name']} tamamlandı.")
            return state
        return node_fn

    graph.add_node(phase["name"], make_node())

for i in range(len(workflow["phases"]) - 1):
    graph.add_edge(workflow["phases"][i]["name"], workflow["phases"][i+1]["name"])

graph.set_entry_point(workflow["phases"][0]["name"])
graph.set_finish_point(workflow["phases"][-1]["name"])

def on_finish(state):
    log("🧩 Tüm aşamalar tamamlandı, DevOpsAgent devreye giriyor...")
    DevOpsAgent().save_output("6", "deploy", {"status": "done"})
    github.commit_and_push("AI-generated build")
    github.trigger_ci_cd()

graph.on("finish", on_finish)
app = graph.compile()
app.run()
