from tools.arxiv import search_arxiv_continuous_gw
from llm_agent.llm import summarize_paper

def run_agent():
    papers = search_arxiv_continuous_gw()
    for paper in papers:
        summary = summarize_paper(paper["title"], paper["summary"])

        print("\n---")
        print("TITLE:", paper["title"])
        print("URL:", paper["url"])
        print(summary)
