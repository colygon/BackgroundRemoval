"""
Main Crew Configuration for Image Background Removal
Agent 49 - CrewAI Integration
"""

from crewai import Crew, Process
from langchain_openai import ChatOpenAI
from agents import (
    create_image_analyst_agent,
    create_background_removal_agent,
    create_image_optimization_agent
)
from tasks import (
    create_image_analysis_task,
    create_background_removal_task,
    create_optimization_task
)
import os


class BackgroundRemovalCrew:
    """
    A CrewAI-powered image background removal system with three specialized agents
    """

    def __init__(self, model="gpt-4o-mini", temperature=0.7):
        """
        Initialize the Background Removal Crew

        Args:
            model: OpenAI model to use for agents
            temperature: Temperature setting for LLM responses
        """
        # Initialize LLM
        self.llm = ChatOpenAI(
            model=model,
            temperature=temperature,
            api_key=os.getenv("OPENAI_API_KEY")
        )

        # Create agents
        self.image_analyst = create_image_analyst_agent(self.llm)
        self.bg_remover = create_background_removal_agent(self.llm)
        self.optimizer = create_image_optimization_agent(self.llm)

    def process_image(self, image_path, output_path=None, max_dimension=2000):
        """
        Process an image through the full crew pipeline

        Args:
            image_path: Path to input image
            output_path: Path for processed output (optional)
            max_dimension: Maximum dimension for optimization

        Returns:
            Result of the crew execution
        """
        # Determine output path
        if output_path is None:
            base_name = os.path.splitext(image_path)[0]
            output_path = f"{base_name}_processed.png"

        # Create tasks
        analysis_task = create_image_analysis_task(
            self.image_analyst,
            image_path
        )

        removal_task = create_background_removal_task(
            self.bg_remover,
            image_path,
            output_path
        )

        optimization_task = create_optimization_task(
            self.optimizer,
            output_path,
            max_dimension
        )

        # Create crew with sequential process
        crew = Crew(
            agents=[self.image_analyst, self.bg_remover, self.optimizer],
            tasks=[analysis_task, removal_task, optimization_task],
            process=Process.sequential,
            verbose=True
        )

        # Execute the crew
        result = crew.kickoff()

        return result


def main():
    """
    Example usage of the Background Removal Crew
    """
    # Initialize crew
    crew = BackgroundRemovalCrew()

    # Process default image
    image_path = "./zebra.jpg"

    if os.path.exists(image_path):
        print(f"Processing {image_path}...")
        result = crew.process_image(image_path)
        print("\n" + "="*50)
        print("CREW EXECUTION COMPLETE")
        print("="*50)
        print(result)
    else:
        print(f"Error: Image not found at {image_path}")
        print("Please provide a valid image path.")


if __name__ == "__main__":
    main()
