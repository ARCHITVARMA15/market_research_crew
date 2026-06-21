#!/usr/bin/env python
import sys
import warnings

from datetime import datetime

from market_research_crew.crew import MarketResearchCrew

warnings.filterwarnings("ignore", category=SyntaxWarning, module="pysbd")


def run():
    """
    Run the crew.
    """
    inputs = {
        "product_idea" : "An AI powered tool that summarizes youtube videos on my channel and posts the summary on various social media platforms like LinkedIn , Instagram, X ,Facebook etc. The tool should also be able to generate a catchy title and description for the video based on the summary. The tool should also be able to generate relevant hashtags for the video based on the summary. The tool should also be able to schedule the posts on various social media platforms based on the best time to post for maximum engagement.",
    }

    try:
        MarketResearchCrew().crew().kickoff(inputs=inputs)
    except Exception as e:
        raise Exception(f"An error occurred while running the crew: {e}")


