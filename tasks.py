# tasks.py
from typing import Tuple, Any
from crewai import Task, TaskOutput
from agents import content_lead

def has_real_grounding(result: TaskOutput) -> Tuple[bool, Any]:
    """
    Heuristic guardrail — not perfect, but catches the exact failure we saw
    live: a fluent article with zero real statistics behind it.
    """
    text = result.raw
    if len(text.split()) < 120:
        return (False, "Article is too short — expand with more researched detail.")
    if not any(ch.isdigit() for ch in text):
        return (False, "No statistics found in the article — re-incorporate the Researcher's figures.")
    return (True, text.strip())

lead_review_task = Task(
    description=(
        "Review the draft article for accuracy, tone, and clarity.\n"
        "Step 1: Give the topic: {topic} to Senior Market Researcher to research 5-7 facts about the topic on which user wanted an article. wait for the response, do not call Content Writer.\n"
        "Step 2: Once you receive the response from Senior Market Researcher, give the facts to Content Writer and ask to create an article. wait for the response.\n"
        "Step 3: If the draft is accurate and well-written, do NOT delegate — just polish "
        "the language and return it. If not accurate or mismatch what Senior Market Researcher share and what Content Writer wrote then ask the writer to write again with facts. maximum rewrite is 2, do not exceed more than 2 request to writer.\n"
        "Return the final, publish-ready article — nothing else."
    ),
    expected_output="The final, polished, publish-ready article about {topic}.",
    agent=content_lead,        # guaranteed access to the draft
)