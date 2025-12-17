"""
Image Processing Agents for Background Removal
Agent 49 - CrewAI Integration
"""

from crewai import Agent
from tools import ImageAnalysisTool, BackgroundRemovalTool, ImageOptimizationTool


def create_image_analyst_agent(llm):
    """
    Agent 1: Image Analysis Agent
    Responsible for analyzing uploaded images and determining the best processing strategy
    """
    return Agent(
        role="Image Analysis Specialist",
        goal="Analyze uploaded images to determine optimal background removal strategy",
        backstory="""You are an expert in image analysis with years of experience
        in computer vision. You can identify image characteristics such as resolution,
        format, complexity, and subject matter. Your analysis helps determine the best
        approach for background removal to ensure high-quality results.""",
        tools=[ImageAnalysisTool()],
        llm=llm,
        verbose=True,
        allow_delegation=False
    )


def create_background_removal_agent(llm):
    """
    Agent 2: Background Removal Agent
    Responsible for executing the background removal process
    """
    return Agent(
        role="Background Removal Specialist",
        goal="Remove backgrounds from images with precision and quality",
        backstory="""You are a master of image segmentation and background removal.
        You specialize in using advanced AI models to separate subjects from backgrounds
        with pixel-perfect accuracy. You understand different removal techniques and
        can handle complex edges, transparent objects, and fine details like hair.""",
        tools=[BackgroundRemovalTool()],
        llm=llm,
        verbose=True,
        allow_delegation=False
    )


def create_image_optimization_agent(llm):
    """
    Agent 3: Image Optimization Agent
    Responsible for post-processing and optimizing the final output
    """
    return Agent(
        role="Image Optimization Specialist",
        goal="Optimize processed images for quality, size, and format requirements",
        backstory="""You are an expert in image optimization and post-processing.
        You know how to balance image quality with file size, apply edge refinements,
        and ensure the final output meets professional standards. You can enhance
        the results of background removal to create polished, production-ready images.""",
        tools=[ImageOptimizationTool()],
        llm=llm,
        verbose=True,
        allow_delegation=False
    )
