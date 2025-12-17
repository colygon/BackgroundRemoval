"""
Custom Tools for Image Processing Agents
Agent 49 - CrewAI Integration
"""

from crewai_tools import BaseTool
from PIL import Image
from rembg import remove
import numpy as np
from io import BytesIO
import os


class ImageAnalysisTool(BaseTool):
    name: str = "Image Analysis Tool"
    description: str = """Analyzes image properties including dimensions, format,
    file size, and complexity. Returns detailed analysis to guide processing decisions."""

    def _run(self, image_path: str) -> str:
        """
        Analyze image and return comprehensive details
        """
        try:
            if not os.path.exists(image_path):
                return f"Error: Image not found at {image_path}"

            # Open and analyze image
            image = Image.open(image_path)
            width, height = image.size
            format_type = image.format
            mode = image.mode
            file_size = os.path.getsize(image_path)

            # Calculate complexity score based on dimensions
            pixel_count = width * height
            complexity = "high" if pixel_count > 2000000 else "medium" if pixel_count > 500000 else "low"

            analysis = f"""
Image Analysis Report:
- Dimensions: {width}x{height} pixels
- Format: {format_type}
- Color Mode: {mode}
- File Size: {file_size / 1024:.2f} KB
- Total Pixels: {pixel_count:,}
- Complexity: {complexity}
- Recommended Processing: {'Resize before processing' if pixel_count > 4000000 else 'Process at full resolution'}
"""
            return analysis

        except Exception as e:
            return f"Error analyzing image: {str(e)}"


class BackgroundRemovalTool(BaseTool):
    name: str = "Background Removal Tool"
    description: str = """Removes background from images using advanced AI models.
    Handles complex edges, fine details, and various subject types."""

    def _run(self, image_path: str, output_path: str = None) -> str:
        """
        Remove background from image and save result
        """
        try:
            if not os.path.exists(image_path):
                return f"Error: Image not found at {image_path}"

            # Open image
            with open(image_path, "rb") as f:
                input_image = f.read()

            # Remove background
            output_image = remove(input_image)

            # Determine output path
            if output_path is None:
                base_name = os.path.splitext(image_path)[0]
                output_path = f"{base_name}_no_bg.png"

            # Save result
            img = Image.open(BytesIO(output_image))
            img.save(output_path, "PNG")

            return f"Background removed successfully. Output saved to: {output_path}"

        except Exception as e:
            return f"Error removing background: {str(e)}"


class ImageOptimizationTool(BaseTool):
    name: str = "Image Optimization Tool"
    description: str = """Optimizes processed images by resizing, compressing,
    and applying enhancements. Ensures optimal quality and file size."""

    def _run(self, image_path: str, max_dimension: int = 2000, quality: int = 95) -> str:
        """
        Optimize image for web or print use
        """
        try:
            if not os.path.exists(image_path):
                return f"Error: Image not found at {image_path}"

            # Open image
            img = Image.open(image_path)
            original_size = os.path.getsize(image_path)
            width, height = img.size

            # Resize if needed
            resized = False
            if width > max_dimension or height > max_dimension:
                if width > height:
                    new_width = max_dimension
                    new_height = int(height * (max_dimension / width))
                else:
                    new_height = max_dimension
                    new_width = int(width * (max_dimension / height))

                img = img.resize((new_width, new_height), Image.LANCZOS)
                resized = True

            # Save optimized version
            base_name = os.path.splitext(image_path)[0]
            output_path = f"{base_name}_optimized.png"
            img.save(output_path, "PNG", optimize=True, quality=quality)

            new_size = os.path.getsize(output_path)
            size_reduction = ((original_size - new_size) / original_size) * 100

            result = f"""
Image Optimization Complete:
- Original Size: {original_size / 1024:.2f} KB
- Optimized Size: {new_size / 1024:.2f} KB
- Size Reduction: {size_reduction:.1f}%
- Resized: {'Yes' if resized else 'No'}
- Output: {output_path}
"""
            return result

        except Exception as e:
            return f"Error optimizing image: {str(e)}"
