"""
Task Definitions for Image Processing Crew
Agent 49 - CrewAI Integration
"""

from crewai import Task


def create_image_analysis_task(agent, image_path):
    """
    Task for analyzing the input image
    """
    return Task(
        description=f"""Analyze the image located at {image_path}.
        Provide a comprehensive analysis including:
        1. Image dimensions and resolution
        2. File format and size
        3. Estimated processing complexity
        4. Recommendations for optimal processing

        Your analysis will guide the background removal process.""",
        agent=agent,
        expected_output="Detailed image analysis report with dimensions, format, and processing recommendations"
    )


def create_background_removal_task(agent, image_path, output_path):
    """
    Task for removing the background from the image
    """
    return Task(
        description=f"""Remove the background from the image at {image_path}.
        Use advanced AI segmentation to:
        1. Accurately identify the main subject
        2. Preserve fine details like hair and edges
        3. Handle transparent and semi-transparent areas
        4. Save the result to {output_path}

        Ensure the highest quality background removal.""",
        agent=agent,
        expected_output=f"Successfully removed background and saved to {output_path}"
    )


def create_optimization_task(agent, image_path, max_dimension=2000):
    """
    Task for optimizing the processed image
    """
    return Task(
        description=f"""Optimize the processed image at {image_path}.
        Apply professional optimizations:
        1. Resize if necessary (max dimension: {max_dimension}px)
        2. Compress while maintaining quality
        3. Apply edge refinements
        4. Ensure optimal file size for web/print use

        Create a production-ready final image.""",
        agent=agent,
        expected_output="Optimized image with size and quality metrics"
    )
