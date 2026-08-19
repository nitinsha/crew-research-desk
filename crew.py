# crew.py
from datetime import datetime

from crewai import Crew, Process
from agents import researcher, writer, content_lead
from tasks import lead_review_task

def run_crew(topic: str) -> str:
    crew = Crew(
        agents=[researcher, writer, content_lead],
        tasks=[lead_review_task],
        process=Process.sequential,
        verbose=True,
    )
    result = crew.kickoff(inputs={"topic": topic, "current_date": datetime.now().strftime("%B %d, %Y"),})
    return result.raw if hasattr(result, "raw") else str(result)